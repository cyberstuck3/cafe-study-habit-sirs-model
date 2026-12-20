# Survey codebook

The survey was run with Google Forms among 6th-semester Mathematics students. All responses are anonymized: names, classes, and timestamps were removed, and each row has only a sequential `respondent_id`. The original questions were in Indonesian and are translated below.

## `survey_likert.csv` (77 respondents)

Likert scale: 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree.

### Susceptible (S1–S5)
| Code | Statement |
|---|---|
| S1 | I feel drawn to study at cafés that my friends post on social media. |
| S2 | When a friend invites me to study at a café, I find it hard to say no. |
| S3 | I believe studying at a café makes me more productive. |
| S4 | I feel left out when campus friends talk about cafés where they study and I have never been there. |
| S5 | When I get bored studying at my boarding house or at home, going to a café is the first option that comes to mind. |

### Active (A1–A5)
| Code | Statement |
|---|---|
| A1 | I currently study at cafés regularly (at least 1–2 times a week). |
| A2 | I am often the one who invites friends to try new cafés for studying. |
| A3 | When I find a comfortable café for studying, I always recommend it in person or share it on social media. |
| A4 | I am willing to set aside part of my allowance specifically to study at cafés with friends. |
| A5 | My friends and I can spend hours at cafés, not only to study but also to follow lifestyle trends. |

### Aware / recovered (R1–R5)
| Code | Statement |
|---|---|
| R1 | Lately I have realized that studying at cafés drains and wastes my monthly allowance. |
| R2 | Studying with friends at cafés often makes me chat more, so my work does not get finished. |
| R3 | I have lost interest in and curiosity about finding new viral cafés. |
| R4 | I have started studying more often at free or cheap places, such as my boarding house, the library, or on campus. |
| R5 | Overall, I study at cafés much less often now than in previous months. |

### Relapse (L1–L5)
| Code | Statement |
|---|---|
| L1 | After a while without studying at cafés, I get bored studying at my boarding house or on campus and want to try the café atmosphere again. |
| L2 | Even when I am limiting myself, I still join if a new viral café appears on my social media feed. |
| L3 | I go back to studying at cafés if there is a big discount or a new café everyone is talking about. |
| L4 | Even if I am tired of café hopping, I give in and join again if my closest friend insists. |
| L5 | My café-studying habit feels like a repeating cycle (diligent → stop because I'm broke or bored → diligent again). |

## `survey_durations.csv` (50 respondents)

Open numeric questions, answers from 0 to 12.

| Column | Question |
|---|---|
| `cafe_visits_3_months` | Over the last 3 months, how many times did you study at a café? |
| `weeks_to_adopt` | When you first started studying at cafés regularly, how long had it been since a friend first invited you or you saw their post? |
| `weeks_to_aware` | How long did it take until the habit first felt under control (because you realized you were overspending or your work was unfinished)? |
| `weeks_to_relapse` | How long do you usually manage to stop or cut back on cafés before you go back to studying at one? |

## `simulation.csv`

Output of `sirs_model.py`: the number of students in each compartment (S, A, R) for weeks 0–50.
