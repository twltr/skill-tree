# Diagram Design provenance

This package combines the Diagram Design 2.6 export, based on
[Cathryn Lavery's Diagram Design](https://github.com/cathrynlavery/diagram-design)
under MIT, with the original Editorial SVG Diagrams contribution, also under MIT.
The supplied Diagram Design export declares 2.6; the exact upstream revision of
that export has not been established. [Source hashes](source-manifest-diagram-design-2.6.json)
cover the original bytes of the retained export files. The import guides,
extractors and gallery now cover draw.io and Excalidraw. The complete export
manifest remains in the archived package. [LICENSE](LICENSE) is the upstream
MIT notice. [Editorial provenance](EDITORIAL-SVG-PROVENANCE.md) and
[LICENSE.editorial](LICENSE.editorial) credit the retained local source and figures.

The unified entrypoint uses Diagram Design's semantic patterns, type references,
geometry, HTML examples, imports and templates. Destination now determines the
artifact. Editorial SVG provides the embedded-figure method, examples, theme
checks and SVG/PDF export. The HTML extraction helper was given a distinct
filename because it has a different input contract. Profile selection, fixed
frames, motion and HTML styling remain optional specializations.

The archive in the Skill Tree preserves the displaced Editorial SVG package.
That historical name has no separate active entrypoint.
