# Interaction: a conversation with a thing

A short lecture on eight skills. You need none of this to use them: say what you want, and `xnm` chooses. What to say stands in [states](../states.md) and [daily software](../practice.md).

## The one idea

Whoever uses a product stands before two gaps. Going there: what can I do here, and how? Coming back: what has happened, and is it what I wanted? Don Norman called them the gulf of execution and the gulf of evaluation. Most designers build the first bridge with love and forget the second. Then people press twice.

![A person and a system, with a gap between them in both directions. Going there: what can I do here? Coming back: what has happened?](figures/interaction/gulfs.svg)

## Find the way

### The flow · `xnm-interaction-flow-design`
**Which steps lead from the wish to the result, and what if it goes differently?**

![A straight way from wish to done, with three bends: back, broken off, no answer. Each bend returns to the way with everything kept.](figures/interaction/interaction-flow-design.svg)

**The heart of it.** A flow is not a row of screens. It is a promise: you get there, and whatever happens on the way, you do not lose what you had. The good way is short to draw. The quality lies in the bends.

**Foundation.** [Altmann and Trafton 2002](sources.md#altmann02): after an interruption the goal has to be called up again, and cues on the spot help. *Evidence: strong.* **In the skill:** what was entered is kept, and every step says where one is.

**Why in this order.** Where do people come from, and what do they hold in their hands? Then the shortest safe way. Then every step is asked: back, broken off, no answer, twice, by two people? What is not confirmed is never called done. "Sent" and "arrived" are two things.

- **Easy mistake:** counting steps. Three clear ones are shorter than one that makes people think.
- **Not for:** the look of the screens.
- **Example:** The bank does not answer. The page says "We are asking the bank. You need not pay again", because the next thought of everybody is to press once more.

### The form · `xnm-form-design`
**What do we really have to ask?**

![Nine fields are questioned. Each is asked who uses the answer. Four stay. The one that can exclude somebody comes first.](figures/interaction/form-design.svg)

**The heart of it.** A form is an exchange: people give effort and data and want something for it. Every field raises the price. The question "who uses this answer?" removes more than any beautiful layout.

**Foundation.** A form is an exchange with a price for each field. Rules for labels and errors come from many single tests, no one theory. *Evidence: craft.* **In the skill:** each field is asked for its use, then left out, inferred or asked.

**Why in this order.** First take away, then arrange. Easy things come first, as in any conversation. One exception stands above it: what can exclude somebody has to come at once. Learning at the end that it was in vain is worse than a hard question at the beginning. Errors stand beside the field and say how to repair. Last, every screen is drawn with an answer in it: a table of fields hides what a person will meet.

- **Easy mistake:** a grey hint in place of a label. It disappears as soon as one needs it.
- **Not for:** the questions of a survey.
- **Example:** For a visa the validity of the passport is asked first, not after the photograph and the payment.

## Give an answer

### States and feedback · `xnm-states-and-feedback-design`
**What does it show when there is nothing, too much, or a fault?**

![One screen in six states: ideal, empty, loading, partly there, too much, failed. Only the first is usually drawn.](figures/interaction/states-and-feedback-design.svg)

**The heart of it.** We design with twelve lovely entries. People begin with none, end with four thousand, and sit in a tunnel in between. The ideal case is one state among many.

**Foundation.** [Hutchins and others 1985](sources.md#hutchins85) describe the distance between what somebody wants and what the system shows. After each act one has to see what happened. *Evidence: model.* **In the skill:** all states of a screen as a list, before the ideal one is drawn.

**Why in this order.** All states are listed and only what truly cannot happen is crossed out. "Nothing" is taken apart, because "nothing yet", "nothing found" and "not allowed to see it" need three different answers. What people had already seen stays, even if loading it anew fails.

- **Easy mistake:** "Something went wrong." What did, and is my text still there?
- **Not for:** finding cases for the whole product.
- **Example:** An empty list of trips shows what one looks like, and one button. A filtered empty list says which filter is on.

### One small moment · `xnm-microinteraction-design`
**How does this one thing answer?**

![A circle of four: trigger, rule, answer, repetition. The answer comes within a tenth of a second.](figures/interaction/microinteraction-design.svg)

**The heart of it.** Trust comes from small answers. Dan Saffer took them apart: trigger, rule, feedback, and what changes over time. Below about a tenth of a second an answer feels like our own doing; that has been known since Robert Miller's work in 1968.

**Foundation.** [Miller 1968](sources.md#miller68) gave limits for waiting, about a tenth of a second to feel direct, about one to keep the thread. [Saffer 2013](sources.md#saffer13) took small interactions apart. *Evidence: strong.* **In the skill:** trigger, rule, answer, and what happens the hundredth time.

**Why in this order.** One job in one sentence; an "and" means two. Then the rule with its edges: twice quickly, no connection, the opposite at once. The sign is as quiet as possible. And it is thought of the hundredth time, when charm has become waiting.

- **Easy mistake:** a celebration for every saved setting.
- **Not for:** a way over several screens.
- **Example:** A heart fills at once. If the server refuses, it empties and says why.

### Motion · `xnm-motion-design-spec`
**What does this movement explain?**

![Two curves of place against time. Coming in starts fast and settles softly. Going out starts softly and leaves fast.](figures/interaction/motion-design-spec.svg)

**The heart of it.** Things do not vanish in the world; they go somewhere. A movement shows where something came from and where it is now, so that nobody has to search. Old animators at Disney knew that nothing starts or stops abruptly. A screen follows the same eye.

**Foundation.** [Tversky and others 2002](sources.md#tversky02) looked at studies on animation and found little proof that it explains better, often because it is too fast. It does help to show where something went. *Evidence: mixed.* **In the skill:** each movement names its job, and there is a version without.

**Why in this order.** First the purpose, and without one the movement goes. Then length, by the way it travels. What comes in brakes, as if it had arrived; what leaves speeds up, as it no longer matters. What a finger can hold runs on a spring, because a spring can be caught and turned round and keeps its speed. For people who become dizzy there is a version without travel that says the same.

- **Easy mistake:** half a second, eighty times a day.
- **Not for:** film or decoration.
- **Example:** A card grows into its page and shrinks back to its place. Nobody asks "where was I?"

### Fingers, mouse, keyboard · `xnm-input-and-gesture-design`
**Can everybody operate it, with whatever they have?**

![A small cross drawn 16 wide has a target of 48. A finger covers about nine millimetres. A swipe has a visible button that does the same.](figures/interaction/input-and-gesture-design.svg)

**The heart of it.** Paul Fitts measured it in 1954: a target is reached faster the larger and the nearer it is. A finger covers about nine millimetres and hides what it touches. And a gesture has no sign; whoever does not know it does not find it.

**Foundation.** [Fitts 1954](sources.md#fitts54): the time to hit a target grows with its distance and falls with its size. It is one of the best confirmed laws of the field. *Evidence: strong.* **In the skill:** size and place from use, and a visible way beside each gesture.

**Why in this order.** First which ways of input there are. Then targets: the sign may be small, the place that answers may not. Then every gesture gets a visible twin. This helps those who cannot swipe and those who never knew. The keyboard shows its place at all times.

- **Easy mistake:** something needed appears only under the mouse. A finger cannot hover.
- **Not for:** what the gesture does afterwards.
- **Example:** Delete by a swipe, and the same in the menu behind the three dots.

## Come and stay

### The first time · `xnm-onboarding-design`
**How soon is it worth it?**

![Two ways to the first value. One goes over tour, account, questions and permission. The other begins with an example and asks for the account when there is something to keep.](figures/interaction/onboarding-design.svg)

**The heart of it.** Newcomers do not want to learn your product. They want to have sent the invoice. Everything before that is a toll. John Carroll observed that people skip instructions and begin; so let them begin.

**Foundation.** [Carroll and Carrithers 1984](sources.md#carroll84): beginners learned faster when advanced functions were blocked at first and their mistakes led nowhere bad. *Evidence: mixed.* **In the skill:** straight to the first result, explaining where it is needed.

**Why in this order.** First what "it was worth it" means, as something one can see. Then everything on the way there is asked: needed now, later, or only by us? An example stands in place of emptiness. The account is asked for when there is something to keep. Explanations come at the moment they are needed.

- **Easy mistake:** five screens of praise with a "Skip" that everybody presses.
- **Not for:** a landing page before the product.
- **Example:** An invoice with invented figures is there already. After changing the first line people know how it works.

### Interrupting · `xnm-notification-design`
**May we disturb now, and for what?**

![Four fields: does the person have to act, and does it lose value with time. Only both together may interrupt.](figures/interaction/notification-design.svg)

**The heart of it.** Attention belongs to the other person. Whoever takes it for something unimportant pays with the next important message, since people switch off all of them at once.

**Foundation.** [Bailey and Konstan 2006](sources.md#bailey06): an interruption in the middle of a task costs more time, mistakes and irritation than one at a break. *Evidence: strong.* **In the skill:** what deserves it, then the moment, then the tone.

**Why in this order.** Two questions sort nearly everything: must they do something, and does it lose value with time? Only two times yes may interrupt. Permission is asked when its use is plain, not at the first start. If several people get the same message, it says who takes it, or each thinks the other one did.

- **Easy mistake:** measuring how many open it, and not how many switch it off.
- **Not for:** answers inside the screen.
- **Example:** "Your gate has changed" interrupts. "We miss you" does not go out.

## What to take home

- Build both bridges. The way back is the forgotten one.
- Say what is confirmed, and never more.
- Think of the hundredth time and of the first, and of the worst moment for both.

All examples are invented. Each skill names its sources at its end: [all skills](../../SKILLS.md).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
