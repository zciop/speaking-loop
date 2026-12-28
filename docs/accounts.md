# Account mode

Set SPEAKING_LOOP_AUTH=required on the API server. The web client supports registration, login and logout; bearer tokens are held in React memory and lost on refresh. The local prototype mode remains the default. Authenticated learner endpoints reject mismatched learner IDs. Before public deployment, add TLS, rate limits, account recovery, CSRF review if cookie sessions are introduced, account deletion, concurrency tests and browser E2E coverage. Do not expose the default local mode publicly. Operator privacy endpoints require separate authorization.
