# Search Strategies

Search period: 1 January 2016 to 1 August 2026.
The same boolean logic was translated into each database's own field syntax:

```
("remote photoplethysmography" OR rPPG OR iPPG OR "contactless photoplethysmography")
AND
(stress OR anxiety OR anxious OR mental OR psychological OR emotion* OR affective OR sympathetic)
```

## PubMed — 46 records

```
("remote photoplethysmography"[tiab] OR rPPG[tiab] OR iPPG[tiab] OR "contactless photoplethysmography"[tiab]
 OR "remote photoplethysmography"[ot] OR rPPG[ot] OR iPPG[ot] OR "contactless photoplethysmography"[ot])
AND
(stress[tiab] OR anxiety[tiab] OR anxious[tiab] OR mental[tiab] OR psychological[tiab] OR emotion*[tiab]
 OR affective[tiab] OR sympathetic[tiab] OR stress[ot] OR anxiety[ot] OR anxious[ot] OR mental[ot]
 OR psychological[ot] OR emotion*[ot] OR affective[ot] OR sympathetic[ot])
```

Filter: Publication Date 2016/01/01 to 2026/08/01.
`[tiab]` = Title/Abstract; `[ot]` = author keywords. The `[ot]` terms return the
identical 46-record set as `[tiab]` alone, so nothing is gained or lost by them.

## Embase — 60 records

```
('remote photoplethysmography':ti,ab,kw OR rppg:ti,ab,kw OR ippg:ti,ab,kw OR 'contactless photoplethysmography':ti,ab,kw)
AND
(stress:ti,ab,kw OR anxiety:ti,ab,kw OR anxious:ti,ab,kw OR mental:ti,ab,kw OR psychological:ti,ab,kw
 OR emotion*:ti,ab,kw OR affective:ti,ab,kw OR sympathetic:ti,ab,kw)
AND [01-01-2016]/sd NOT [02-08-2026]/sd
```

Note: the `[sd]` field reflects when a record was added to Embase, not its true
publication date, so publication dates were double-checked by hand.

## Scopus — 249 records

```
TITLE-ABS-KEY ( ( "remote photoplethysmography" OR rppg OR ippg OR "contactless photoplethysmography" )
AND ( stress OR anxiety OR anxious OR mental OR psychological OR emotion* OR affective OR sympathetic ) )
AND PUBYEAR > 2015 AND PUBYEAR < 2027
```

PUBYEAR is year-level only; 2026 records near the cutoff were checked
individually against their actual publication dates.

## IEEE Xplore — 103 records

Command Search, fields restricted to Document Title, Abstract and Author
Keywords (not "All Metadata"), year filter 2016–2026:

```
("Document Title":"remote photoplethysmography" OR "Document Title":rPPG OR "Document Title":iPPG
 OR "Document Title":"contactless photoplethysmography" OR "Abstract":"remote photoplethysmography"
 OR "Abstract":rPPG OR "Abstract":iPPG OR "Abstract":"contactless photoplethysmography"
 OR "Author Keywords":"remote photoplethysmography" OR "Author Keywords":rPPG OR "Author Keywords":iPPG
 OR "Author Keywords":"contactless photoplethysmography")
AND
("Document Title":stress OR "Document Title":anxiety OR "Document Title":anxious OR "Document Title":mental
 OR "Document Title":psychological OR "Document Title":emotion* OR "Document Title":affective
 OR "Document Title":sympathetic OR "Abstract":stress OR "Abstract":anxiety OR "Abstract":anxious
 OR "Abstract":mental OR "Abstract":psychological OR "Abstract":emotion* OR "Abstract":affective
 OR "Abstract":sympathetic OR "Author Keywords":stress OR "Author Keywords":anxiety
 OR "Author Keywords":anxious OR "Author Keywords":mental OR "Author Keywords":psychological
 OR "Author Keywords":emotion* OR "Author Keywords":affective OR "Author Keywords":sympathetic)
```

## Web of Science — 148 records

Core Collection, Advanced Search. Each concept block is searched across the
Title (TI), Abstract (AB), and Author Keywords (AK) fields, and the two blocks
are combined with AND:

```
(TI=("remote photoplethysmography" OR rPPG OR iPPG OR "contactless photoplethysmography")
 OR AB=("remote photoplethysmography" OR rPPG OR iPPG OR "contactless photoplethysmography")
 OR AK=("remote photoplethysmography" OR rPPG OR iPPG OR "contactless photoplethysmography"))
AND
(TI=(stress OR anxiety OR anxious OR mental OR psychological OR emotion* OR affective OR sympathetic)
 OR AB=(stress OR anxiety OR anxious OR mental OR psychological OR emotion* OR affective OR sympathetic)
 OR AK=(stress OR anxiety OR anxious OR mental OR psychological OR emotion* OR affective OR sympathetic))
```

## Verification search — depression terms

Because depression was not an explicit term in the psychological-terms block, the
search was re-run with depression terms added (run 8 October 2026). Every record
returned was already in the screening log; no eligible study was missed by the
original terms.

PubMed (returned 5 records):

```
("remote photoplethysmography"[tiab] OR rPPG[tiab] OR iPPG[tiab] OR "contactless photoplethysmography"[tiab])
AND depress*[tiab]
```

Filter: Publication Date 2016/01/01 to 2026/08/01.

OpenAlex (title and abstract, journal articles, 1 January 2016 to 1 August 2026;
returned 6 records):

```
("remote photoplethysmography" OR rPPG OR iPPG OR "contactless photoplethysmography")
AND (depression OR depressive OR depressed)
```

The additional included study (Jhon et al. 2026) was not returned by any of these
searches, nor by the main database searches, because its title and abstract do not
contain the photoplethysmography terms. It was identified through citation searching
and entered through the other-methods arm of the PRISMA flow diagram.
