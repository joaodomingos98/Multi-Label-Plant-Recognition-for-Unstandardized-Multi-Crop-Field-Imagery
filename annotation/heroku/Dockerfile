FROM heartexlabs/label-studio:latest

COPY start.sh /usr/local/bin/label-studio-heroku-start
RUN chmod +x /usr/local/bin/label-studio-heroku-start

ENTRYPOINT ["/usr/local/bin/label-studio-heroku-start"]
