<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9">
<xsl:output method="html" encoding="UTF-8" indent="yes"/>
<xsl:template match="/">
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><meta name="robots" content="noindex"/><title>Reveal · XML sitemap</title>
<style>body{margin:0;background:#e9e5de;color:#121214;font:15px/1.5 system-ui,sans-serif}main{max-width:900px;margin:0 auto;padding:48px 20px}h1{font:600 34px/1.2 Georgia,serif;margin:0 0 8px}p{color:#45433f}a{color:#121214}li{padding:6px 0;border-bottom:1px solid #d6d0c5;list-style:none}ul{padding:0}</style></head>
<body><main><h1>Reveal · XML sitemap</h1>
<p>This file is for search engines. Readers will find every page, by section, on the <a href="/sitemap/">sitemap page</a>.</p>
<xsl:if test="s:sitemapindex"><ul><xsl:for-each select="s:sitemapindex/s:sitemap"><li><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></li></xsl:for-each></ul></xsl:if>
<xsl:if test="s:urlset"><p><xsl:value-of select="count(s:urlset/s:url)"/> pages</p><ul><xsl:for-each select="s:urlset/s:url"><li><a href="{s:loc}"><xsl:value-of select="s:loc"/></a></li></xsl:for-each></ul></xsl:if>
</main></body></html>
</xsl:template>
</xsl:stylesheet>
