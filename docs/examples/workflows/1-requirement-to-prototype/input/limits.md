# Technical limits: extending a loan

Synthetic example: product, people, documents and values are invented.

Note of 11 March 2026. Written by Jonas Pahl, developer of the desk system.

1. The app gets the list of loans with: tool, due date, number of extensions used, safety check due (yes or no). It does **not** get whether somebody has reserved the tool.
2. The app sends the request for an extension to the desk system. The usual answer takes 1 to 3 seconds. On busy days we have seen 10.
3. Possible answers: `EXTENDED` with the new date, `RESERVED`, `LIMIT`, `CHECK_DUE`. The refusals carry no further data, so no date and no name.
4. The app stops waiting after 15 seconds. The desk system may still have done the extension. Asking for the list again shows the date that counts.
5. The desk system does not notice when the same request comes twice. The second one is a second extension.
6. The desk system sends the emails, not the app.
