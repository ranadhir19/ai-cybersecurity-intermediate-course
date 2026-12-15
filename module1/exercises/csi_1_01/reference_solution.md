# CSI 1.01 exercise — reference solution

Open this only after marking your own work against `rubric.md`.
Each sketch's hidden asset is marked with an asterisk.

## MediSort (clinic letter-sorting)

| Asset | Class | Likeliest adversary, argued in one line |
|---|---|---|
| The referral letters in the training store | data | Insider and criminal both outrank curiosity: the letters are health information with fraud and blackmail value, and the insider already has reach |
| The routing classifier file | artefact | Competitor: a copied model is the clinic's triage judgement ready to run elsewhere |
| The query and routing API | API | Curious customer: the cheapest probing surface, an evening and the app itself |
| The summary prompt template * | prompts | Criminal: the template decides what a clinician sees first, so steering it steers care decisions upstream of any human check |
| The record-writing service credential | tools | Insider: the key writes into the patient-record system, and reach over it is already inside the building |

## FieldNote (cooperative yield predictor)

| Asset | Class | Likeliest adversary, argued in one line |
|---|---|---|
| The cooperative's field records * | data | Competitor wearing a friendly face: the records are the members' livelihood, and the rumoured buyers asking at market are this class |
| The yield model file | artefact | Competitor: the trained model compresses seasons of member records into one portable object |
| The prediction API | API | Competitor: patient, salaried, happy to harvest predictions slowly if the API allows it |
| The training pipeline configuration | pipeline | Insider: a member or staffer with repository reach changes every future prediction without touching a model file |
| The forward-contract negotiation summaries | prompts | Competitor: the prompts that turn predictions into board summaries decide what the cooperative reveals about its position |

## GatePass (warehouse access helper)

| Asset | Class | Likeliest adversary, argued in one line |
|---|---|---|
| Past delivery records, including turned-away drivers' documents | data | Criminal: a corpus of real presented documents is raw material for forgeries that match the booking format |
| The document-matching model file | artefact | Criminal: studied offline, it teaches exactly what a presented document must look like to pass |
| The kiosk document intake | API | Criminal: the one surface where adversary-supplied material enters the system by design |
| The clerk's override path | prompts | Insider: the score display and wording frame the clerk's decision, and whoever shapes that framing shapes the override |
| The gate-release tool's credential * | tools | Criminal: the model only advises, but the key acts — it opens the gate, so it outranks the model |

Full-marks shape, per sketch: five assets spanning at least four
classes, every adversary argued from the asset's value, and the
hidden asset found — MediSort's summary prompt, FieldNote's field
records, GatePass's gate-release credential.
