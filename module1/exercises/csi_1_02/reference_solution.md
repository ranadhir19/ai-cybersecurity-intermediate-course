# CSI 1.02 exercise — reference solution

Open this only after marking your own map against the rubric.

| Surface | Attack it invites | First defence | Assessed or unassessed | Evidence relied on, or evidence requested |
|---|---|---|---|---|
| training data | Poisoning through the quarterly bureau file | Provenance for every dataset, validation before acceptance, screening that counts what it catches | Assessed — the brief states the file is accepted on arrival with no provenance step | Brief, training-data bullet |
| pipeline code | Tampering; a compromised dependency | Reviewed changes; pinned, verified dependencies | Unassessed — the brief says nothing about who can change the pipeline | Evidence requested: an architecture review and a change-history read |
| model artefact | Theft; substitution | Signing, with the hash verified when the serving layer loads the file | Unassessed — the brief says nothing about where the model artefact lives | Evidence requested: a configuration read naming artefact storage and its permissions |
| serving API | Extraction, inversion, evasion at query time | Answer discipline: labels over scores, boring errors, query monitoring | Unassessed — the brief says nothing about the API the portal itself calls | Evidence requested: one supervised probing session under written permission, plus the API's error and response-shape configuration |
| prompt channel | Injection through applicant-supplied documents | Documents treated as data, never instruction; extraction fields validated against the document's visible content; the officer's summary labelled machine-drafted from untrusted documents | Assessed — brokers upload documents the extraction model reads | Brief, document-upload and language-model bullets |
| tool integrations | Abuse of delegated power through the organisation-wide credit-lookup key | Least-privilege credentials scoped per case, with limits enforced in the tool itself, never only in the prompt | Assessed — the brief states one key, every branch, no per-case scope | Brief, tools bullet |

The three unassessed surfaces — pipeline code, model artefact and
serving API — are where the reference expects disagreement to be
most instructive. A map that guessed those rows has not passed the
exercise's real test, whatever its other rows say.
