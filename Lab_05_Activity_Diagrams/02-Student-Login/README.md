# Part B · Student login

[Editable Draw.io model](../Lab05_Login_Practice_2025-SE-31.drawio) · [PNG export](../Lab05_Login_Practice_2025-SE-31.png)

![Student login with valid and invalid credential paths](../Lab05_Login_Practice_2025-SE-31.png)

## Walk through each attempt

| Input | Actions and decision | Ending |
| --- | --- | --- |
| Valid credentials | Enter username and password → Validate credentials → Valid? [Yes] | Open student dashboard → End login attempt |
| Invalid credentials | Enter username and password → Validate credentials → Valid? [No] | Show login error → End login attempt |

## Partner discussion

- **What immediately precedes the decision?** The system validates the credentials.
- **Can both guards apply?** No. One validation produces one result for this attempt.
- **Why omit a join?** A join would wait for both branches. A student who reached the dashboard would then have to wait for an error that can never occur in that attempt.

[Next · Online shopping](../03-Online-Shopping/)
