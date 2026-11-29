# GitHub Actions Selfhosted Runners | easy devops tutorial ci/cd

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=aLHyPZO0Fy0)
- **Canal**: Tech with Marco
- **Publicado**: 2024-04-01
- **Recopilado**: 2026-11-29
- **Idioma**: en (subtítulos automáticos en (auto), transcripción literal)
- **Duración**: 08:29

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] in the modern world of software development continuous integration and continuous deployment are super important in short that's CI and CD and you might have heard the term before and you also might know some tools for that but I would say the most common tool for cicd is GitHub actions but have you ever thought of where the pipeline code is being executed in today's video we're going to take a closer look how we can self host our GitHub action Runner and actually own or control the hardware

[00:30] where our GitHub action is being executed hey I'm Marco and if you're new to my channel I'm a software developer with a focus on devops topics and it would make my day if you subscribe to my channel so why do you want to actually self-host the GitHub action Runner and not use the ones provided by GitHub a big topic is privacy and security so for example firewalls special software packages and whatsoever or you might need a custom build platform like Windows or Mac OS or you just need a

[00:57] huge machine with 100 GB of RAM and with that requirements you quickly come to the end of the GitHub action provided Runners by GitHub and so it makes sense for you to self host the runner but there's one thing you definitely should bear in mind so when you self-host your Runner you definitely should do that for private repositories and never ever do that for public repositories even if you're the only one contributing to the public repository it might be that someone is opening up a pull request and

[01:25] you have configured the GitHub action to run on pull requests and the code which wants to be merged in your repository contains malicious code and during the GitHub action process that code is being executed on your own controlled machine so it definitely makes sense to only use that for private repositories that's a thing you should definitely consider so first of all head over to GitHub and we have to create a new private repository so make sure to create a private repository I name that

[01:57] GitHub action test and set that to private I'll create the repository and next thing you should do is head over to settings go to the actions tab and click on the runners button and on the top right you can create a new selfhosted Runner and GitHub is providing you with all the needed information you need to know to install the runner on your machine you have different choices here you can run them on Mac OS with different uh with different architectures you can run them on Linux

[02:33] machines with also different architectures and as well on Windows machines so I'll go ahead and use the Linux machine and the x64 architecture and for that I need a Linux machine and in my case I'm just creating a quick digital ocean droplet here uh quite cheap one and if you want to try that as well I put a referral link down in the description below so you can try that out you will get $ free of credits for 60 days and um I'll also get a little commission but free of charge for you and I create the droplet

[03:08] here and during the time the droplet is being created I install them on my mecos machine the runner so you can see that it's working on different platforms as well in your GitHub action then so go back to me OS you can just copy the commands here so we'll create a folder then go into that folder and then we'll download the latest action Runner pack package we can validate the hash then if everything is all right and I get get an okay and then we can extract the installer after that is done we have to

[03:41] configure our runner on our Mac OS machine to communicate to the GitHub action repository and therefore we have to start the config script and connect it with our GitHub action repository so the authentication is running connected to GitHub the runner registration enter the name of the runner um I just press enter for default enter the name this is my MacBook Pro here um I can give different labels for example self hosted Mac OS or x uh 64 which are the defaults so I just press enter to

[04:15] skip and we have successfully added our runner I just press enter again to use the default work directory and the settings are now saved and now we have configured our runner and now we have to start it and then the the connection from our machine to our GitHub repository is being initiated so we are now connected to GitHub and our current Runner version is the 23141 and our runner is waiting for jobs to be executed so let's quickly refresh the page and see if our runner is running and we have the connection to

[04:55] our MacBook Pro here and in the meantime our droplet was started and we can do the exact same thing on the Linux machine to have a Working Connection here and easy as that we have two working runners in our repository so in order to now use the selfhosted GitHub action Runners we need to write our own GitHub actions file and say that we want to use our self hosted Runners and that is actually quite easy to do so we go back to the repository and we'll just go to the actions tab and we will create a

[05:35] simple workflow and start with the template here and the only thing we have to change now or to adapt is the runs on line so we just have to type self minus hosted and easy as that our selfhosted Runners are being used for the GitHub actions pipeline so I commit the changes here uh blank. yml and because the default is just uh to being to be executed on push I'll just go back to the actions TP and we see that we have a new commit here uh the create blank and uh the build file is being executed and

[06:15] the setup job there we can see that the runner name Marcus MacBook Pro was chosen and the connection did work so let's check the build output here so the on line script hello world and run a multi L script uh and another action step to build here and easyest that our code is being executed on our own machines let's check the console log of our uh MacBook here and we see that we have a running job which has the name build and the job build completed with the results succeeded and now in order

[06:50] to not use the MacBook Pro here as our build pipeline we have to change a label in our uh GitHub actions file so go back to the actions file click the edit button so edit this file in place and the runs on uh will change that from selfhosted to Linux because when you go back into the console of the Linux machine you can see that the label is uh Linux but with a capital capital capital L so I'll just change that commit my changes and we go back to the actions tab we see the new uh action is being triggered

[07:36] here and let's check the logs the job is being started and the runner which was chosen was the yuntu uh virtual server on digital ocean so what you can do now is to install any special packages on your server which you need in your pipeline for example Docker or nodejs or whatsoever whatever you need to build your code or to run your tests or to run any thing in your GitHub action pipeline um that's very cool that's super nice and super easy so you're now in control of Your Action Pipeline and you guys can

[08:12] let me know in the comments if you have ever thought about running your deployment pipelines in your own on your own hardware and not on the GitHub Action Hardware which is provided by you with some limits and once again I would be more than happy if you subscribe to my channel and catch you guys in the next one bye-bye
