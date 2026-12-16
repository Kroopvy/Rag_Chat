pipeline {
    agent any

    // options {
    //     timeout(time: 60, unit: 'MINUTES')
    // }     

    // environment {
    //     AWS_REGION = 'us-east-1'
    //     ECR_REPO = 'rag-repo'
    //     IMAGE_TAG = 'v2'      
    //     SERVICE_NAME = 'ragMedChat'
    // }

    stages {
        stage('Clone GitHub Repo') {
            steps {
                script {
                    echo 'Cloning GitHub repo to Jenkins...'
                    checkout scmGit(branches: [[name: '*/main']], extensions: [], userRemoteConfigs: [[credentialsId: 'ghtoken', url: 'https://github.com/Kroopvy/Rag_Chat.git']])
                  //  checkout scmGit(branches: [[name: '*/main']], extensions: [], userRemoteConfigs: [[credentialsId: 'ragChat_tok', url: 'https://github.com/Kroopvy/Rag_Chat.git']])
                 }
            }
        }

        // stage('Build, Scan, and Push Docker Image to ECR') {
        //     steps {
        //         withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-ecr']]) {
        //             script {
        //                 def accountId = sh(script: "aws sts get-caller-identity --query Account --output text", returnStdout: true).trim()
        //                 def ecrUrl = "${accountId}.dkr.ecr.${env.AWS_REGION}.amazonaws.com/${env.ECR_REPO}"
        //                 def imageFullTag = "${ecrUrl}:${IMAGE_TAG}"

        //                 sh """
        //                 aws ecr get-login-password --region ${AWS_REGION} | docker login --username AWS --password-stdin ${ecrUrl}
        //                 docker build --progress=plain -t ${env.ECR_REPO}:${IMAGE_TAG} .
        //                 trivy image --severity HIGH,CRITICAL --cache-dir --format json -o trivy-report.json ${env.ECR_REPO}:${IMAGE_TAG} || true
        //                 docker tag ${env.ECR_REPO}:${IMAGE_TAG} ${imageFullTag} 
        //                 docker push ${imageFullTag}
        //                 """

        //                 archiveArtifacts artifacts: 'trivy-report.json', allowEmptyArchive: true
        //             }
        //         }

        //     steps{
        //      script {
        //         sh """
        //         docker builder prune -f --keep-storage 10GB
        //         """
        //     }
        // }

        //  stage('Deploy to AWS App Runner') {
        //     steps {
        //         withCredentials([[$class: 'AmazonWebServicesCredentialsBinding', credentialsId: 'aws-ecr']]) {
        //             script {
        //                 def accountId = sh(script: "aws sts get-caller-identity --query Account --output text", returnStdout: true).trim()
        //                 def ecrUrl = "${accountId}.dkr.ecr.${env.AWS_REGION}.amazonaws.com/${env.ECR_REPO}"
        //                 def imageFullTag = "${ecrUrl}:${IMAGE_TAG}"

        //                 echo "Triggering deployment to AWS App Runner..."

        //                 sh """
        //                 SERVICE_ARN=\$(aws apprunner list-services --query "ServiceSummaryList[?ServiceName=='${SERVICE_NAME}'].ServiceArn" --output text --region ${AWS_REGION})
        //                 echo "Found App Runner Service ARN: \$SERVICE_ARN"

        //                 aws apprunner start-deployment --service-arn \$SERVICE_ARN --region ${AWS_REGION}
        //                 """
        //             }
        //         }
        //     }
        // }
    
}

}