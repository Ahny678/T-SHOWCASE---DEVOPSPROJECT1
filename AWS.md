````markdown
# T's Showcase - Jenkins & CI/CD Setup on AWS EC2 (via Launch Template)

This guide sets up a CI/CD environment using Jenkins on an Ubuntu 22.04 EC2 instance. The environment is provisioned with Git, Docker, Docker Compose, and Jenkins in a Docker container. The EC2 instance is launched via a reusable **Launch Template** for consistency.

---

## Prerequisites

- AWS account with EC2 permissions
- SSH key pair for the EC2 instance
- Basic knowledge of Linux commands and Docker

---

## Step 1: Create a Launch Template

1. Go to **EC2 → Launch Templates → Create Launch Template**.
2. Configure the template:
   - **AMI**: Ubuntu 22.04
   - **Instance Type**: t3.micro
   - **Key Pair**: select your existing key or create a new one
   - **Security Group**:
     - SSH (22) → Your IP
     - HTTP (80) → Anywhere
     - Custom TCP (5000 for Flask) → Anywhere
     - Custom TCP (8080 for Jenkins) → Anywhere
3. Save the template. You now have a repeatable configuration for future instances.

---

## Step 2: Launch EC2 from Template

1. Click **Launch Instance from Template**.
2. Select your template and launch the instance.
3. Once the instance is running, **download the key pair** (if not already done) and set permissions:

```bash
chmod 600 ~/Downloads/t-showcase-key.pem
```
````

4. SSH into the instance:

```bash
ssh -i ~/Downloads/t-showcase-key.pem ubuntu@<EC2_PUBLIC_IP>
```

---

## Step 3: Provision the EC2 Instance

Create a provisioning script `provision.sh` on the instance:

```bash
#!/bin/bash

# Update and upgrade system packages
echo "Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install Git, Docker, and Docker Compose
echo "Installing Git, Docker, and Docker Compose..."
sudo apt install -y git docker.io docker-compose-v2 curl

# Start and enable Docker
echo "Starting and enabling Docker..."
sudo systemctl start docker
sudo systemctl enable docker

# Add current user to Docker group
echo "Adding user to Docker group..."
sudo usermod -aG docker $USER
newgrp docker
```

Make it executable and run it:

```bash
chmod +x provision.sh
./provision.sh
```

---

## Step 4: Deploy Jenkins in Docker

1. Pull the Jenkins LTS image:

```bash
docker pull jenkins/jenkins:lts
```

2. Run Jenkins:

```bash
docker run -d \
  --name jenkins \
  -p 8080:8080 -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  -v /var/run/docker.sock:/var/run/docker.sock \
  jenkins/jenkins:lts
```

3. Retrieve the initial admin password:

```bash
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

4. Access Jenkins at `http://<EC2_PUBLIC_IP>:8080` and unlock it using the password.

---

## Step 4: Deploy Jenkins in Docker

1. Create a Jenkinsfile in your github folder (the same place docker compose lives) and paste this in

```bash
pipeline {
    agent any
    stages {
        stage('Clone Code') {
            steps {
                // Replace with your GitHub repository URL
                git branch: 'main', url: '[https://github.com/your-username/your-repo.git](https://github.com/your-username/your-repo.git)'
            }
        }
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t flask-app:latest .'
            }
        }
        stage('Deploy with Docker Compose') {
            steps {
                // Stop existing containers if they are running
                sh 'docker compose down || true'
                // Start the application, rebuilding the flask image
                sh 'docker compose up -d --build'
            }
        }
    }
}
```

---

## Notes

- Jenkins persists its data in the `jenkins_home` Docker volume.
- Mounting the Docker socket allows Jenkins to run Docker commands from pipelines.
- Launch Templates make your EC2 setup reproducible and versionable.
- Consider restricting access and using HTTPS for production deployments.
- You IP may change after a while so ensure to always reset your IP port to 'My IP' in the 22 inbound rule of your security group or you might not be able to ssh after a few days

---

## Stop Jenkins

```bash
docker stop jenkins
docker rm jenkins
```
