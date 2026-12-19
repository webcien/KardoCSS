<?php

namespace WebCien\KardoCSS;

/**
 * KardoCSS - Framework CSS Mobile-First
 * 
 * Clase principal para integración con proyectos PHP.
 * Proporciona métodos para incluir los archivos CSS de KardoCSS.
 * 
 * @package WebCien\KardoCSS
 * @version 1.7.0
 * @author Juan Quezada
 * @license MIT
 */
class KardoCSS
{
    /**
     * Versión de KardoCSS
     */
    const VERSION = '1.7.0';

    /**
     * Ruta base del paquete
     * 
     * @var string
     */
    protected static $basePath;

    /**
     * Obtiene la ruta base del paquete
     * 
     * @return string
     */
    public static function getBasePath(): string
    {
        if (self::$basePath === null) {
            self::$basePath = dirname(__DIR__);
        }
        return self::$basePath;
    }

    /**
     * Obtiene la ruta al archivo CSS completo
     * 
     * @return string
     */
    public static function getCssPath(): string
    {
        return self::getBasePath() . '/dist/kardocss.css';
    }

    /**
     * Obtiene la ruta al archivo CSS minificado
     * 
     * @return string
     */
    public static function getMinifiedCssPath(): string
    {
        return self::getBasePath() . '/dist/kardocss.min.css';
    }

    /**
     * Obtiene la URL del CDN para el CSS minificado
     * 
     * @param string|null $version Versión específica (null para latest)
     * @return string
     */
    public static function getCdnUrl(?string $version = null, string $file = 'kardocss.min.css'): string
    {
        $version = $version ?? self::VERSION;
        // v1.7.0: las etiquetas del repositorio llevan "v" (v1.7.0)
        if ($version !== 'latest' && preg_match('/^\d/', $version)) {
            $version = 'v' . $version;
        }
        return "https://cdn.jsdelivr.net/gh/webcien/KardoCSS@{$version}/dist/{$file}";
    }

    /**
     * Genera el tag <link> para incluir KardoCSS
     * 
     * @param bool $minified Usar versión minificada (default: true)
     * @param bool $useCdn Usar CDN en lugar de archivo local (default: false)
     * @param array $attributes Atributos adicionales para el tag
     * @param string|null $baseUrl URL pública de la carpeta dist/ (v1.7.0), p. ej. "/vendor/kardocss/dist".
     *                             Sin ella y sin CDN se usa la ruta del disco (comportamiento anterior).
     * @return string
     */
    public static function link(bool $minified = true, bool $useCdn = false, array $attributes = [], ?string $baseUrl = null): string
    {
        $file = $minified ? 'kardocss.min.css' : 'kardocss.css';
        if ($useCdn) {
            $href = self::getCdnUrl(null, $file);
        } elseif ($baseUrl !== null) {
            $href = rtrim($baseUrl, '/') . '/' . $file;
        } else {
            $href = $minified ? self::getMinifiedCssPath() : self::getCssPath();
        }

        $attrs = array_merge([
            'rel' => 'stylesheet',
            'href' => $href
        ], $attributes);

        $attrString = '';
        foreach ($attrs as $key => $value) {
            $attrString .= sprintf(' %s="%s"', $key, htmlspecialchars($value, ENT_QUOTES, 'UTF-8'));
        }

        return "<link{$attrString}>";
    }

    /**
     * Incluye el CSS directamente (inline)
     * 
     * @param bool $minified Usar versión minificada (default: true)
     * @param string|null $nonce Nonce de la política CSP (v1.7.0)
     * @return string
     */
    public static function inline(bool $minified = true, ?string $nonce = null): string
    {
        $path = $minified ? self::getMinifiedCssPath() : self::getCssPath();
        
        if (!file_exists($path)) {
            throw new \RuntimeException("KardoCSS file not found: {$path}");
        }

        $css = file_get_contents($path);
        $nonceAttr = $nonce !== null ? ' nonce="' . htmlspecialchars($nonce, ENT_QUOTES, 'UTF-8') . '"' : '';
        return "<style{$nonceAttr}>{$css}</style>";
    }

    /**
     * Obtiene el contenido del CSS
     * 
     * @param bool $minified Usar versión minificada (default: true)
     * @return string
     */
    public static function getContent(bool $minified = true): string
    {
        $path = $minified ? self::getMinifiedCssPath() : self::getCssPath();
        
        if (!file_exists($path)) {
            throw new \RuntimeException("KardoCSS file not found: {$path}");
        }

        return file_get_contents($path);
    }

    /**
     * Obtiene la versión de KardoCSS
     * 
     * @return string
     */
    public static function getVersion(): string
    {
        return self::VERSION;
    }

    /**
     * Verifica si los archivos CSS existen
     * 
     * @return bool
     */
    public static function isInstalled(): bool
    {
        return file_exists(self::getCssPath()) && file_exists(self::getMinifiedCssPath());
    }
}

