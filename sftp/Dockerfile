# Только изолированная демонстрация SFTP, не промышленный SSH-сервер.
FROM alpine:3.20
RUN apk add --no-cache openssh && \
    adduser -D -h /home/demo -s /bin/ash demo && \
    echo 'demo:training-only' | chpasswd && \
    mkdir -p /run/sshd && \
    printf '\nPermitRootLogin no\nPasswordAuthentication yes\nAllowUsers demo\n' >> /etc/ssh/sshd_config
EXPOSE 2222
CMD ["sh", "-c", "ssh-keygen -A && /usr/sbin/sshd -D -e -p 2222"]
