<h1 align="center">Hi, I'm Mahmut Can Özgan 👋</h1>

<p align="center">
  <b>Software Engineer from Ankara, Turkey</b><br/>
  I build web products with TypeScript, React and Next.js — and open-source machine learning tools in Rust 🦀
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/mahmut-can-%C3%B6zgan/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://x.com/canozganjs"><img src="https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white" alt="X"/></a>
  <a href="https://stackoverflow.com/users/17900351/can-%c3%96zgan"><img src="https://img.shields.io/badge/Stack%20Overflow-F58025?style=for-the-badge&logo=stackoverflow&logoColor=white" alt="Stack Overflow"/></a>
  <img src="https://komarev.com/ghpvc/?username=Mahmutcano&style=for-the-badge&color=0e75b6&label=Profile+views" alt="Profile views"/>
</p>

---

## 🦀 Featured: [learnkit](https://github.com/Mahmutcano/learnkit)

**scikit-learn's workflow, in Rust.** Pipelines, preprocessing, cross-validation, grid search and metrics with the API Python developers already know — pure Rust, and tested to give the same results as scikit-learn.

```rust
let model = Pipeline::new()
    .transform("scale", StandardScaler::new())
    .estimator("clf", LogisticRegression::new());

let mut search = GridSearchCV::new(model, ParamGrid::new().add("clf__c", [0.1, 1.0, 10.0]));
search.fit(x.view(), y.view())?;
```

<p>
  <a href="https://github.com/Mahmutcano/learnkit"><img src="https://img.shields.io/github/stars/Mahmutcano/learnkit?style=social" alt="Stars"/></a>
  <img src="https://img.shields.io/badge/license-MIT%20%7C%20Apache--2.0-blue" alt="License"/>
  <img src="https://img.shields.io/badge/status-early%20release-orange" alt="Status"/>
</p>

⭐ A star helps the project grow — and contributors are very welcome!

---

## 🚀 Recent projects

| Project | What it is | Stack |
|---|---|---|
| [**learnkit**](https://github.com/Mahmutcano/learnkit) | scikit-learn style machine learning library for Rust | Rust |
| [**energy**](https://github.com/Mahmutcano/energy) | Industrial energy monitoring (SCADA) platform using the IEC 60870-5-104 protocol | TypeScript |
| [**kesit**](https://github.com/Mahmutcano/kesit) | Motion Studio: turn a script into a motion video in one click, with AI | JavaScript |
| [**realtimeai**](https://github.com/Mahmutcano/realtimeai) | AI video generator with authentication and subscriptions (Clerk, Stripe) | Next.js · TypeScript |
| [**feedback-sdk**](https://github.com/Mahmutcano/feedback-sdk) | Drop-in cookie consent and feedback widgets | Vue.js |

---

## 🛠️ Tech stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,js,react,nextjs,vue,redux,tailwind,sass&perline=8" alt="Frontend"/><br/>
  <img src="https://skillicons.dev/icons?i=nodejs,php,laravel,rust,postgres,mysql,mongodb,redis&perline=8" alt="Backend"/><br/>
  <img src="https://skillicons.dev/icons?i=firebase,git,github,vscode&perline=8" alt="Tools"/>
</p>

---

## 📊 GitHub activity

<p align="center">
  <img src="https://streak-stats.demolab.com?user=Mahmutcano&theme=tokyonight&hide_border=true" alt="GitHub streak"/>
</p>

---

<p align="center">
  <b>Currently:</b> growing <a href="https://github.com/Mahmutcano/learnkit">learnkit</a> into the go-to toolkit for machine learning in Rust.<br/>
  Want to collaborate or contribute? Open an issue or reach out on <a href="https://www.linkedin.com/in/mahmut-can-%C3%B6zgan/">LinkedIn</a>.
</p>
