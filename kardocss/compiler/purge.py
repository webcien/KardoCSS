"""
CSS Purger for KardoCSS
Removes unused CSS classes from the compiled CSS to reduce file size
"""

import re
from pathlib import Path
from typing import List, Set, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CSSPurger:
    """
    Purges unused CSS classes from compiled CSS.
    
    Scans HTML/JS/JSX/Vue/etc files to find used classes and removes unused ones.
    Can reduce CSS file size by 80-90% in production.
    """
    
    def __init__(self, css_content: str, prefix: str = "k-"):
        """
        Initialize the purger with CSS content.
        
        Args:
            css_content: The full CSS content to purge
            prefix: Prefijo de clases de la configuración (v1.7.0)
        """
        self.prefix = prefix
        self.css_content = css_content
        self.used_classes: Set[str] = set()
        self.all_classes: Set[str] = set()
        self._extract_all_classes()
    
    def _extract_all_classes(self) -> None:
        """Extract all class names from the CSS content."""
        from kardocss.compiler.transform import _classes
        for name in _classes(self.css_content):
            if self._is_candidate(name):
                self.all_classes.add(name)
        
        logger.info(f"Found {len(self.all_classes)} total classes in CSS")

    def _is_candidate(self, name: str) -> bool:
        """
        Clases que el purgado puede quitar: las del framework (k-…, k-md:…,
        dark:k-…) y los componentes heredados sin prefijo. Las clases de estado
        (.dark, .active, .open, .is-stuck…) no cuentan.
        """
        from kardocss.compiler.transform import LEGACY
        return (name.startswith(self.prefix) or f":{self.prefix}" in name
                or name in LEGACY)
    
    def scan_files(self, patterns: List[str], base_dir: str = ".") -> None:
        """
        Scan files for used CSS classes.
        
        Args:
            patterns: List of glob patterns to scan (e.g., ['**/*.html', '**/*.jsx'])
            base_dir: Base directory to start scanning from
        """
        import glob
        files_scanned = 0
        
        for pattern in patterns:
            # v1.7.0: admite rutas absolutas y ** (Path.glob solo aceptaba relativas)
            if not Path(pattern).is_absolute():
                pattern = str(Path(base_dir) / pattern)
            for name in glob.glob(pattern, recursive=True):
                file_path = Path(name)
                if file_path.is_file():
                    self._scan_file(file_path)
                    files_scanned += 1
        
        logger.info(f"Scanned {files_scanned} files")
        logger.info(f"Found {len(self.used_classes)} used classes")
    
    def _scan_file(self, file_path: Path) -> None:
        """
        Scan a single file for CSS class usage.
        
        Args:
            file_path: Path to the file to scan
        """
        try:
            content = file_path.read_text(encoding='utf-8', errors='ignore')
            
            # v1.7.0: cualquier palabra que pueda ser una clase (incluye k-md:p-4,
            # dark:k-bg-gray-900, k-w-1/2 y los componentes heredados sin prefijo).
            # Se comparan después por coincidencia exacta.
            for token in re.findall(r'[\w:/.-]+', content):
                self.used_classes.add(token)
        
        except Exception as e:
            logger.warning(f"Error scanning {file_path}: {e}")
    
    def add_safelist(self, classes: List[str]) -> None:
        """
        Add classes to the safelist (always keep these classes).
        
        Args:
            classes: List of class names or patterns to always keep
        """
        for cls in classes:
            if '*' in cls or '?' in cls:
                # Pattern matching
                pattern = cls.replace('*', '.*').replace('?', '.')
                for css_class in self.all_classes:
                    if re.match(pattern, css_class):
                        self.used_classes.add(css_class)
            else:
                self.used_classes.add(cls)
        
        logger.info(f"Added {len(classes)} classes to safelist")
    
    def purge(self, keep_base_styles: bool = True) -> str:
        """
        Quita las reglas cuyas clases no se usan (v1.7.0).
        
        Un selector se conserva si todas sus clases candidatas están en uso
        (coincidencia exacta); una regla se conserva si le queda algún selector.
        Recorre también @media y @container, y quita los bloques vacíos.
        Las reglas sin clases candidatas (base, :root, @keyframes) se conservan.
        
        Args:
            keep_base_styles: se mantiene por compatibilidad; las reglas base
                no tienen clases candidatas y siempre se conservan.
        
        Returns:
            Purged CSS content
        """
        from kardocss.compiler.transform import map_rules, split_selectors, _classes

        if not self.used_classes:
            logger.warning("No used classes found. CSS will be heavily purged!")

        def keep(head, ctx):
            kept = []
            for sel in split_selectors(head):
                classes = [c for c in _classes(sel) if self._is_candidate(c)]
                if all(c in self.used_classes for c in classes):
                    kept.append(sel)
            return ", ".join(kept) if kept else None

        purged_css = map_rules(self.css_content, keep)
        
        # Calculate savings
        original_size = len(self.css_content)
        purged_size = len(purged_css)
        savings = ((original_size - purged_size) / original_size) * 100
        
        logger.info(f"Purged CSS: {original_size} → {purged_size} bytes ({savings:.1f}% reduction)")
        
        return purged_css
    
    def get_stats(self) -> dict:
        """
        Get statistics about the purging process.
        
        Returns:
            Dictionary with statistics
        """
        return {
            'total_classes': len(self.all_classes),
            'used_classes': len(self.used_classes),
            'unused_classes': len(self.all_classes - self.used_classes),
            'usage_percentage': (len(self.used_classes) / len(self.all_classes) * 100) if self.all_classes else 0,
        }


def purge_css(
    css_content: str,
    scan_patterns: List[str],
    base_dir: str = ".",
    safelist: Optional[List[str]] = None,
    keep_base_styles: bool = True
) -> str:
    """
    Convenience function to purge CSS in one call.
    
    Args:
        css_content: The CSS content to purge
        scan_patterns: List of glob patterns to scan for used classes
        base_dir: Base directory to scan from
        safelist: List of classes to always keep
        keep_base_styles: Whether to keep base styles
    
    Returns:
        Purged CSS content
    
    Example:
        >>> purged = purge_css(
        ...     css_content=compiled_css,
        ...     scan_patterns=['**/*.html', '**/*.jsx'],
        ...     safelist=['k-container', 'k-btn-*']
        ... )
    """
    purger = CSSPurger(css_content)
    purger.scan_files(scan_patterns, base_dir)
    
    if safelist:
        purger.add_safelist(safelist)
    
    stats = purger.get_stats()
    logger.info(f"Usage: {stats['used_classes']}/{stats['total_classes']} classes ({stats['usage_percentage']:.1f}%)")
    
    return purger.purge(keep_base_styles=keep_base_styles)

