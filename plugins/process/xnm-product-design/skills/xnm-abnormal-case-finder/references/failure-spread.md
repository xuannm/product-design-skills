# One fault, followed to its end

Read when the feature rests on several services, devices or people, or when a failure can cost money, rights, health or data. A page that only reads from one source does not need it: the matrix is enough.

The matrix asks "what can go wrong at this step?". This page asks four things it leaves out: how far does one fault reach, what still works, where does the product stop when it does not know, and how do we know that it is over?

## 1. What the task cannot do without
List what the main task needs: services, sign-in, data, device, network, a person who approves. Mark each:

| | Means | When it is away |
|---|---|---|
| **Needed** | without it the task has no true result | the task stops in an orderly way (3) |
| **Extra** | the result is right without it, only poorer | leave it out, say so if somebody would miss it, go on |

The finding is often here: an extra that is built like something needed. Recommendations that do not load must not stop a checkout. Whether the build really lets go of it is a question for engineering.

## 2. Follow it, in both directions
**Forward, from the fault.** For each needed thing, and each one that several screens share:

`what fails → first seen where, by whom → what else then shows or does something wrong → what the person believes and does → what ends it`

- **Look past the screen:** messages already sent, jobs waiting, totals, exports, other roles, partner systems, support.
- **The person carries it on too:** pays twice, calls, copies an old figure into another file.
- **What ends it?** A check, a limit, a queue that waits, a person who notices. Nothing named: that is the finding.
- **Not noticed** goes before noticed. A wrong total that looks right travels furthest.

**Backward, from the harm.** Take the one to three results that must never happen ("charged and no order", "sent to the wrong person"). Ask what has to be true for each, and whether it needs *one* thing or several *together*. Repair first where one thing is enough. Then ask of the several: **do they hang on the same cause?** Two safeguards that both read the same service, or a status page on the server that is down, are one.

## 3. Less, but true
Between "all" and "nothing" lie steps. Draw only those the product really has; the others are proposals for engineering.

| Step | Holds when | Still works | Closed, and what it says | Goes back when |
|---|---|---|---|---|
| Full | | | | |
| Without extras | an extra is away | the main task | the extra, quietly | it answers again |
| Look, do not change | writing is not certain | reading, with the time of the data | actions, with the reason | see 4 |
| Taken in, done later | the receiver is away and waiting does no harm | entering | "received", never "done" | the queue is empty and checked |
| Orderly stop | nothing true can be said | what was entered is kept; another way | the task | see 4 |

- **Where does it stop when it does not know?** Choose the state that does least harm and can still be put right, and say for whom. It is not always "off" or "no": a payment waits, a door that people must leave by opens, a reminder for medicine still comes. Where two people are harmed in different ways, the owner of the risk decides, not the design.
- **A reduced step is not a lie.** Old, estimated or partial data carries its mark on every screen, in the export too.
- **The other way must carry the load.** "Please call us" fails when everybody calls. Ask who answers, and how many.
- **A way that is never used is not known to work.** Ask when it was last tried.
- Few steps. If people cannot say which one they are in, there are too many.

## 4. Over, or only quiet?
"The service answers again" is not "it is put right". Before the message goes away:

| Ask | Shown by |
|---|---|
| Does the main task run to its **end**? | one real case carried through, not a green light |
| What happened to what was **under way**? | each one: done, not done, not known; no doubles |
| Is what was **shown or sent** wrong meanwhile put right? | list of who was reached, and the correction |
| Do both sides hold **the same**? | counted or compared, with the time |
| Does everything come back **at once**? | order and pace set; no flood of old messages |
| Does the person **know**? | those who were told of the trouble learn its end, and what they still have to do |

Who may say "over" has a name. Until then: "Working again. We are still checking payments from 9:10 to 9:40."

## What goes into the answer
Into the usual table, one row for each finding, with the chain in "Situation". For a feature with much at stake add: needed and extra · the chains that nothing ends · steps of service · proof of recovery · questions with their owner. For the level take the consequence, as in the skill.

**Left out on purpose:** no product of three scores for severity, frequency and detection, and no probability of human error. Both look exact and rest on figures that a design team does not have. If the organisation keeps such an analysis, take its results with their source and hand yours to its owner. This page does not replace a safety analysis.

**Example** (invented, a tool library that takes deposits). Fault: the payment service answers late. Forward: the desk sees "failed" and presses again; two deposits are held; the evening total agrees with neither; the member finds out from the bank. Nothing ends it before the member does: Critical. Less, but true: the tool goes out, the deposit is "being checked", the button for a second one is closed. Over when every deposit from that hour is settled as held once or not at all, and the members with two have been told. For engineering: can the service say whether a request arrived?

**Sources:** needed and extra parts, and reduced service: AWS Well-Architected Framework, REL05-BP01 (graceful degradation). Another way that is never exercised hides faults: Jacob Gabrielson, "Avoiding fallback in distributed systems", Amazon (2019), who therefore advises against many of them. Faults that spread, simple and practised reduced service, and coming back step by step: "Addressing Cascading Failures" in Google's *Site Reliability Engineering*. All three are written for operating software; the step to what people see and do is our own judgement. Forward and backward follow the thought of failure mode and effects analysis and fault tree analysis, without their scores; the standards were not read.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
