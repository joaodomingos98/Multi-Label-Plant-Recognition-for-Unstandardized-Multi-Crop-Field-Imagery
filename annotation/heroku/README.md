# Label Studio on Heroku

Deploys the Label Studio annotation tool for the SK plant images so that you, Marteinn, and Astrid can all label from their own browsers.

## How it works

- **Web dyno**: the official `heartexlabs/label-studio` image, started by `start.sh`, which binds to Heroku's `$PORT` and sets `LABEL_STUDIO_HOST`.
- **Postgres**: the Heroku Postgres add-on stores projects, tasks, and annotations. `start.sh` derives the `POSTGRE_*` variables from Heroku's `DATABASE_URL`.
- **Labeling config**: `labeling-config.xml` is the multi-label genus configuration (28 genera from `data/SK/genus_classes.csv`) to paste into the Label Studio project after first login.

## Prerequisites on your PC

- [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli) installed and `heroku login` completed (opens a browser).
- Docker Desktop running.
- A Heroku account with a payment method (dynos and Postgres are paid; there is no free tier).

## Deploy

Replace `<app-name>` with a unique app name, for example `sk-plant-annotation`.

```bash
# 1. Create the app and the Postgres database
heroku apps:create <app-name>
heroku addons:create heroku-postgresql:essential-0 --app <app-name>

# 2. Tell Label Studio its public hostname (must match the app URL)
heroku config:set --app <app-name> \
  LABEL_STUDIO_HOST="https://<app-name>.herokuapp.com"

# 3. Build the image and push it to the Heroku container registry
cd annotation/heroku
docker build -t label-studio-heroku .
heroku auth:token | docker login --username=_ registry.heroku.com --password-stdin
docker tag label-studio-heroku registry.heroku.com/<app-name>/web
docker push registry.heroku.com/<app-name>/web

# 4. Release it to the web dyno
heroku container:release web --app <app-name>
heroku open --app <app-name>
```

The `heroku auth:token | docker login` pipe keeps your token on your machine — never paste it into chat or commit it.

## First login and team setup

1. Open the app URL and create the admin account.
2. Create a project, choose **Labeling Interface → Code**, and paste the contents of `labeling-config.xml`.
3. Import the SK images under **Data Import**.
4. Under **Settings → Members**, add accounts for Marteinn and Astrid with the annotator role.

## Persistence warning

Heroku dyno filesystems are ephemeral: **uploaded images are lost when the dyno restarts** (labels and project data survive in Postgres). For real annotation work, connect an S3-compatible bucket as cloud storage in the project settings so images stay in your own bucket. This also keeps the farmers' photos out of the dyno filesystem.

## Logs and scaling

```bash
heroku logs --tail --app <app-name>
heroku ps:scale web=1 --app <app-name>
```
