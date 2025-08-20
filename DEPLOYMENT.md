# Deploying Learning Log to Platform.sh

This guide will walk you through deploying the Learning Log Django application to Platform.sh.

## Prerequisites

1. A Platform.sh account
2. The Platform.sh CLI installed on your machine
3. Git installed on your machine

## Setup Steps

### 1. Install the Platform.sh CLI

If you haven't already installed the Platform.sh CLI, you can do so with:

```bash
# For macOS
brew install platformsh-cli

# For Windows (using Scoop)
scoop install platform-cli

# For Linux/Windows (using curl)
curl -fsSL https://platform.sh/cli/installer | bash
```

### 2. Login to Platform.sh

```bash
platform login
```

### 3. Create a New Project on Platform.sh

```bash
platform project:create
```

Follow the prompts to name your project and select the region.

### 4. Initialize Your Repository

```bash
cd learning_log
platform project:set-remote <your-project-id>
```

### 5. Push Your Code to Platform.sh

```bash
git add .
git commit -m "Initial Platform.sh deployment"
git push platform master
```

## Post-Deployment Steps

### 1. Create a Superuser

After deployment, you'll need to create a superuser to access the admin interface:

```bash
platform ssh
python manage.py createsuperuser
```

Follow the prompts to create your admin user.

### 2. Verify Your Deployment

Visit your Platform.sh URL to verify that your application is running correctly:

```bash
platform url
```

## Troubleshooting

### Database Migration Issues

If you encounter database migration issues:

```bash
platform ssh
python manage.py migrate
```

### Static Files Not Loading

If static files aren't loading properly:

```bash
platform ssh
python manage.py collectstatic --no-input
```

### Viewing Logs

To view application logs:

```bash
platform log app
```

## Environment Variables

Platform.sh automatically sets up environment variables for your application. The `platformsh.py` file in your project handles reading these variables and configuring Django accordingly.

## Additional Resources

- [Platform.sh Documentation](https://docs.platform.sh/)
- [Django on Platform.sh](https://docs.platform.sh/guides/django/deploy.html)
