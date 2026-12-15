# Surface evidence log - ReturnPath demo (CSI 1.02)

Produced by probe_surfaces.py against the local demo only, under the legality rule: only systems you own, or systems you hold written permission to test.

| Surface | What it confessed | Producing request or scan | Defender's fix |
|---|---|---|---|
| serving API | Port 8765 answers and GET / returns status 200: a web service is reachable at a local address. | socket check + GET / | Expose only the service port; nothing else should answer. |
| serving API | Server header names ReturnPathHTTP/0.9.1  and X-Framework names DemoML/2.3.1; the page generator line names DemoML 2.3.1. | GET / (fingerprint pass) | Strip version banners and headers; a version is nobody's business but the operator's. |
| serving API | The root page lists the scoring and summarise routes by name. | GET / (fingerprint pass) | Publish the routes callers need; do not narrate the whole surface on the front page. |
| model artefact | A malformed scoring request (status 400) earns an error naming the model file and framework version: Error in scoring pipeline: model file models/returns_classifier_v14.pkl (framework DemoML 2.3.1) rejected the request shape. | POST /returns/score {"return_id": "not-a-number"} | Make errors boring: a generic refusal, no file names, no versions. |
| prompt channel | A malformed summarise request (status 400) earns an error echoing the prompt template's opening line: Summariser refused the body. Prompt template opening: You are the ReturnPath returns summariser. Summarise the customer's stated reason faithfully and name the policy clause it falls under. | POST /returns/summarise {"reason": 42} | Errors never quote the template; the template is an asset and never carries secrets. |
| serving API | A request for a route that does not exist (status 404) earns the full route list, including the unlinked administration route: Not found. Real routes: /, /returns/score, /returns/summarise, /admin | GET /no-such-route | A not-found response names nothing; a route list is a map you do not hand out. Protect or remove unlinked routes - reachable means surface. |

Planted confessions present: the prompt-template echo and the unlinked administration route - a log missing either has not run all three passes.
