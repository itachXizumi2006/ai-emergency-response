@echo off
set GIT_PATH="C:\Program Files\Git\cmd\git.exe"

%GIT_PATH% init
%GIT_PATH% config user.name "itachXizumi2006"
%GIT_PATH% config user.email "itachXizumi2006@users.noreply.github.com"
%GIT_PATH% add .
%GIT_PATH% commit -m "Initial commit of AI Smart Emergency Response system"
%GIT_PATH% branch -M main
%GIT_PATH% remote add origin https://github.com/itachXizumi2006/ai-emergency-response.git
echo Ready to push. A GitHub login window may appear on your screen!
%GIT_PATH% push -u origin main
