# Internationalising 50ohm

## 1. The 50ohm.de website — starting point

- Organisation based on German amateur radio licence classes.
- Question identification and numbering based on the German question catalogue.
- Teaching material, questions and user interface in German.
- German names for teaching content files, also used in links.
- Images containing German text.
- Legal references, links, videos and services specific to Germany.
- DARC visual identity and presentation.
- Some text and pages embedded in the generator.

## 2. The ideal situation

- Licence classes and syllabuses defined by each jurisdiction.
- Chapter organisation and numbering defined for each publication.
- Stable identifiers for questions, content and media.
- Multiple language versions attached to the same object.
- Technical content and validated translations shared across countries.
- Regulatory content and local resources specific to each country.
- Illustration text translated separately from the drawing.
- Content, languages and presentation supplied independently of the generator.
- Integrated navigation and language switching.
- Website defined in a configuration file.

## 3. The Swiss project — where are we now?

- Website available in German, French and Italian.
- Content and questions organised as multilingual canonical objects.
- Stable internal identifiers and German source references retained for updates.
- Glossary, translation, checks and human review tools in place.
- Drawings translated and reviewed through language-specific variants.
- Interface text and embedded pages largely extracted from the generator.
- Swiss branding and navigation between languages operational.
- A preparation tool reconstructs the data expected by the generator.
- The same content base feeds the current generator and the Next prototype.

### What still needs to be generalised

- Configuration of classes, chapters and numbering for any country.
- Full presentation customisation through external resources.
- Internal link labels and URLs in the target language, resolved from stable identifiers.
- Remaining dependencies on German names and conventions.
- Separation of drawing text and geometry.
- Organisation of content and translation sharing across countries.

## 4. Proposed overall solution

### The canonical model stores the objects

- Questions, teaching material and media with stable identifiers.
- Language versions, source references and validation states.

### A shared collection makes translated data reusable

- Technical content, questions, media and validated translations reusable across countries.
- Each translation linked to the object identifier and its source revision.
- Shared validation responsibilities and criteria to be defined.
- Each distribution chooses the versions it publishes and adds its local content.
- Shared corrections and translations requiring reassessment identified during updates.

### A file describes the website

- Country, languages and licence classes.
- Questions and content to publish, with their class assignments.
- Chapters, ordering, titles and numbering.
- Presentation, local resources and enabled features.

### A tool prepares the data

- Selects and assembles objects according to the website description.
- Prepares languages, media, numbers and links in the target language.
- Checks references and produces the input expected by Next.

### Next generates the website

- Consumes a shared, documented data interface.
- Produces pages, navigation, search and website assets.
- Applies the supplied languages and presentation.
- Keeps a lightweight core independent of country-specific rules.

```mermaid
flowchart TD
    Shared["Validated multilingual shared collection"] --> Prepare["Data preparation tool"]
    Local["Canonical local content"] --> Prepare
    Config["Website description<br/>classes, languages, chapters, presentation"] --> Prepare
    Prepare --> Input["Website data<br/>shared interface"]
    Input --> Next["Next generator"]
    Next --> Site["Distribution website"]
```

The Swiss project already follows this pipeline. The next step is to make the
remaining Swiss-specific and inherited German choices configurable, and to
organise the shared content collection.

## Illustrations for the presentation

### One object, multiple languages

```mermaid
flowchart TD
    Object["Object identified by a stable key"] --> DE["German version"]
    Object --> FR["French version"]
    Object --> IT["Italian version"]
    Object --> Source["Source references"]
    DE --> StatusDE["DE validation state"]
    FR --> StatusFR["FR validation state"]
    IT --> StatusIT["IT validation state"]
```

### Sharing validated translations — proposed workflow

```mermaid
flowchart LR
    Source["Object and source revision"] --> Translation["Translation"]
    Translation --> Review["Checks and validation"]
    Review --> Shared["Shared language version"]
    Shared --> CH["Swiss publication"]
    Shared --> Other["Publication in another jurisdiction"]
    Source --> Update["New source revision"]
    Update --> Recheck["Translations requiring reassessment"]
    Recheck --> Review
```

## Examples from the current canonical model

The metadata below reproduces every field present in the files of the two
selected objects. The teaching content excerpts show the expressions and
references retained in the language versions.

### A teaching section

Actual directory structure in `50ohm-contents-ch`.

```text
canonical/sections/sc_d0ddf45e700c/
├── object.meta.json
├── object.references.json
├── object.annotations.json
├── body.de.md
├── body.fr.md
└── body.it.md
```

#### Complete metadata — `object.meta.json`

Identity, source identifiers, languages, revision tracking, file hash,
reconstruction, review states and text storage locations.

```json
{
  "active": true,
  "asset_files": {},
  "id": "sc_d0ddf45e700c",
  "identifiers": [
    {
      "id_system": "file_stem",
      "id_value": "polarmodulation",
      "preferred": true
    }
  ],
  "languages": [
    "de",
    "fr",
    "it"
  ],
  "metadata": {
    "lifecycle": {
      "status": "active"
    },
    "source_tracking": {
      "files": {
        "contents/sections/polarmodulation.md": "dc8b603fdf5732061d3b1292bec901c404c61e329dc4dfd416409462b0e130af"
      },
      "revision": "fe759f95bfac5d6e9a98533fe2b29f9f181b6bf4",
      "status": "active"
    }
  },
  "object_type": "section_article",
  "reconstruction": {
    "strategy": "replace_source_file",
    "targets": [
      {
        "kind": "localized_text_file",
        "path": "contents/sections/polarmodulation.md"
      }
    ]
  },
  "review_states": [
    {
      "language": "de",
      "state": "imported_approved"
    },
    {
      "language": "fr",
      "state": "to_be_reviewed"
    },
    {
      "language": "it",
      "state": "to_be_reviewed"
    }
  ],
  "source": {
    "format": "md",
    "key": "polarmodulation",
    "path": "contents/sections/polarmodulation.md"
  },
  "text_slots": [
    {
      "slot_key": "body_markdown",
      "slot_type": "markdown",
      "sort_order": 0,
      "storage": {
        "files": {
          "de": "body.de.md",
          "fr": "body.fr.md",
          "it": "body.it.md"
        },
        "kind": "text_file"
      },
      "translation_group_key": null
    }
  ]
}
```

#### Recorded references — `object.references.json`

```json
[
  {
    "inline_alias": "polar_modulator",
    "inline_label": null,
    "raw_marker": "[ref:polar_modulator]",
    "relation_type": "references_embedded_alias",
    "sort_order": 2,
    "source_slot_key": "body_markdown",
    "target_id_system": "inline_alias",
    "target_id_value": "polar_modulator",
    "target_object_type": null
  },
  {
    "inline_alias": "polar_modulator",
    "inline_label": "Polar Modulator",
    "raw_marker": "[picture:1117:polar_modulator:Polar Modulator]",
    "relation_type": "embeds_drawing",
    "sort_order": 3,
    "source_slot_key": "body_markdown",
    "target_id_system": "drawing_id",
    "target_id_value": "1117",
    "target_object_type": "drawing"
  }
]
```

#### Recorded annotations — `object.annotations.json`

```json
[
  {
    "annotation_key": "Polarmodulation",
    "annotation_type": "index_term",
    "annotation_value": null,
    "raw_marker": "[index:Polarmodulation]",
    "sort_order": 1,
    "source_slot_key": "body_markdown"
  }
]
```

#### Teaching content — `body.de.md`

First paragraph of the German file.

```markdown
Ein bereits seit Jahrzehnten bekanntes Verfahren findet seit einiger Zeit verstärkt Anwendung im Amateurfunk: die *Polarmodulation* [index:Polarmodulation].
```

#### Teaching content — `body.fr.md`

Corresponding first paragraph in French.

```markdown
Une méthode connue depuis des décennies connaît depuis quelque temps un regain d'intérêt dans le radioamateurisme : la *modulation polaire* [index:Polarmodulation].
```

Another actual passage from the same file, including cross-references and formulas.

```markdown
L'illustration [ref:polar_modulator] montre le schéma bloc avec lequel cette idée est généralement mise en œuvre aujourd'hui. Les deux composantes du signal $I(t)$ et $Q(t)$ (décrites dans la section [sec:iq_verfahren]) sont converties en amplitude instantanée $A(t)$ et en phase instantanée $\varphi(t)$ :


$A(t)=\sqrt{I^2(t)+Q^2(t)}$


$\varphi(t)=\operatorname{atan2}\left(Q(t),I(t)\right)$
```

The Italian version is stored in `body.it.md` under the same object identifier.

### A question

Actual directory structure in `50ohm-question-pool`.

```text
pool/questions/q_2b6952b4b445/
├── question.meta.json
├── question.de.json
├── question.fr.json
└── question.it.json
```

#### Complete metadata — `question.meta.json`

Internal identity, displayed code, class, creation date, external mappings
and review states for each language.

```json
{
  "id": "q_2b6952b4b445",
  "internal_code": "ED214",
  "class_level": 0,
  "created_at": null,
  "external_refs": [
    {
      "id": "eqr_23b303bbc7ca",
      "question_id": "q_2b6952b4b445",
      "provider": "DARC",
      "external_question_code": "ED214",
      "external_chapter_code": "ED",
      "external_uuid": "",
      "DARC_id": 138
    }
  ],
  "review": {
    "de": "approved",
    "fr": "to_be_reviewed",
    "it": "to_be_reviewed"
  }
}
```

#### Complete French content — `question.fr.json`

```json
{
  "question_id": "q_2b6952b4b445",
  "language": "fr",
  "question": "Que représente le circuit suivant ?",
  "answer_a": "Circuit bouchon",
  "answer_b": "Circuit absorbant",
  "answer_c": "Passe-bande",
  "answer_d": "Passe-bas",
  "picture_question_url": 755,
  "picture_answer_a_url": null,
  "picture_answer_b_url": null,
  "picture_answer_c_url": null,
  "picture_answer_d_url": null
}
```
