# Engineering Trust

An independent engineering publication by [Karteek Ponnuru](https://github.com/karteekponnuru) about designing, building and scaling security products.

## ScanOps 01 · The 95% accuracy paradox

Can your team review the alert queue in 20 hours and still catch 95 of 100 real issues? Try the quiz, adjust the assumptions and inspect the decision behind the release gate.

Open [the standalone lab](docs/accuracy.html) in a browser. Run `node test.mjs` from the project root for the model checks. No build step or dependencies.

All examples use synthetic data. The calculator rounds expected counts to whole cases. It does not scan code or process repository contents. No data is collected by the app.

## Publication

Serve main → /docs on GitHub Pages. Link directly to accuracy.html for chapter one. Publish each chapter only when its example, assumptions, tests and decision record are ready. Verify the live page before sharing the corresponding post.

This personal project does not represent my employer.
