# Linux 101

**Notes for the Linux 101 Course:**

## Topics:

1. [Introduction](#Introduction)
2. [Filesystem](#Filesystem)
3. [Users and Groups](#Users-and-Groups)
4. [Installing Software](#Installing-Software)
5. [Shells](#Shells)
6. [Other Utilities](#Other-Utilities)
7. [Process Management](#Process-Management)
8. [Regex and Scripting](#Regex-and-Scripting)

<br>

## Introduction

* Basic commands:

  * ```whoami``` - prints username

  * ```hostname``` - prints name of host

  * ```pwd``` - prints current working directory

  * ```ls``` - list contents of directory

  * ```cd``` - change directory

  * ```man <command>``` - manual page for any command

  * ```info <command>``` - alternative to ```man```

* Resources such as [Explainshell](https://explainshell.com/) can be used to understand commands.

* Commands will also have arguments and options; we can combine multiple single-character options.

* Text file contents can be viewed using basic programs like ```more```, ```less``` and ```cat```.

* ```cat``` can be used to concatenate files as well; for example, ```cat file1.txt file2.txt``` will print contents of both files.

* If we run ```cat``` without a filename, it echoes whatever we type.

* ```cat``` can be used with redirectional operators as well; for example ```cat file1.txt file3.txt > combined.txt``` redirects the output to 'combined.txt' file.

<br>

## Filesystem

* ```man hier``` shows us a description of the Linux filesystem hierarchy.

* Despite multiple directories and mount points being used, they are all part of the same filesystem.

* The config for how the different drive partitions are mounted can be found in ```/etc/fstab```.

* ```mount``` can be used to mount partitions at different mount points on filesystem.

* ```df``` displays disk filesystem space usage of all mounted partitions, and ```du``` displays disk usage of files & directories on disk.

* Absolute paths always start from the root of the filesystem and ignore current working directory; relative paths are paths from current working directory.

* ```ls -l file.txt``` shows the last modification time of a file; to update the modification time, we can run ```touch file.txt``` - but this will create the file if it does not exist.

* For filename with spaces, we can either escape the space character like ```cat file\ name.txt```, or place the enter name in quotes like ```cat "file name.txt"```.

* Globbing examples:

  * ```ls file*.txt``` - matches text files starting with 'file'

  * ```ls file?.txt``` - matches text files starting with 'file' and having another character after that

  * ```ls **/*.txt``` - matches text files across directories

  * ```ls file[123].txt``` - matches text files starting with 'file' and having '1', '2', or '3' after that

  * ```ls file[a-zA-Z].txt``` - matches text files starting with 'file' and having any of the letters in the provided range after that

* ```ln``` can be used to create hard and soft links:

  * Hard link points to physical location of file on storage - ```ln hello.txt hello-hardlink.txt``` creates a hard link for 'hello.txt'.
  
  * Changes in original file will follow in hard link - original file can be deleted, but hard link still persists.

  * Soft (symbolic) link references file or directory on filesystem - ```ln -s hello.txt hello-softlink.txt``` creates a soft link.

  * If the resource is removed from filesystem, the soft link will not work.

* Compressing & archiving files:

  * ```zip tmp/backup.zip f1.txt f2.txt f3.txt``` - creates zip file

  * ```unzip -l tmp/backup.zip``` - lists contents of zip file

  * ```zip -r tmp/backup-dir.zip dir1 dir2``` - creates zip file of directory contents

  * ```tar cvf backup.tar file?.txt dir?``` - archives files and directories matching the format

  * ```tar tvf backup.tar``` - lists contents of archive

  * ```tar xvf backup.tar``` - extracts files from archive

  * ```gzip backup.tar``` - compresses archive

  * ```gunzip backup.tar.gz``` - decompresses archive

* Searching in filesystem:

  * ```find . -name 'file*.txt'``` - finds files with specific format in current & sub-directories

  * ```find . -iname 'file*.txt'``` - case-insensitive search

  * ```locate file.txt``` - searches from a database of file names from entire filesystem

<br>

## Users and Groups

* ```users```, ```who``` and ```w``` commands can be used to check the users logged into the system.

* ```/etc/passwd``` file contains user info like username and home directory location.

* ```/etc/shadow``` contains the username and hash.

* ```/etc/group``` contains info about groups.

* File and directory permissions can be viewed using ```ls -la```.

* Execute permission for a directory determines if the user can execute a command inside the directory.

* Modifying permissions and ownership:

  * ```chmod g-w hello.txt``` - removes group-write permission

  * ```chmod a=,u=r hello.txt``` - changes permission for all users to none, and adds read permission for user (file owner)

  * ```chmod 664 hello.txt``` - read-write permission for user & group, and only read permissions for everyone else

  * ```sudo chown mike hello.txt``` - change user ownership of file

  * ```sudo chgrp mike hello.txt``` - change group ownership of file

* ```sudo -u anotheruser cat restricted.txt``` allows us to read the file as another user.

* ```su newuser``` can be used to switch user.

* ```passwd``` can be used to change the user's password; ```sudo passwd newuser``` to change another user's password.

<br>

## Installing Software

* Debian-based systems:

  * ```apt update``` - update info

  * ```apt list --upgradable``` - check if installed apps can be upgraded

  * ```apt upgrade``` - upgrade existing packages

  * ```apt search pdftk``` - search for package

  * ```apt show pdftk``` - show info about package

  * ```apt install pdftk-java``` - install package

  * ```apt remove pdftk-java``` - uninstall package

  * ```apt purge pdftk-java``` - uninstall package and remove config files

  * ```apt autoremove``` - remove unrequired dependencies

* RedHat systems:

  * ```yum check-update``` - check for updates

  * ```yum update``` - check for updates and upgrade installed packages

  * ```yum search qpdf``` - search package

  * ```yum info qpdf``` - info on package

  * ```yum install qpdf``` - install package

  * ```yum remove qpdf``` - remove package

* Manually installing software:

  ```shell
  wget <link to archive>
  # download source code for app

  tar xfz code.tar.gz
  # extract from archive

  cd code

  # go through installation notes if any

  ./configure
  # creates a Makefile

  make
  # compile code

  sudo make install
  # install app
  ```

<br>

## Shells

* Currently running shell stores important config info and environment variables.

* ```printenv``` - show environment variables for current shell.

* PATH - list of directories searched in order to find commands to be executed.

* There are 2 types of environment variables - global and local - global can be accessed by anything executing in shell, but local can be accessed only by the script in which it was defined (shell variables).

  ```shell
  # in shell
  COUNT_LOCAL=24
  # creates local or shell variable

  echo $COUNT_LOCAL
  # 24

  bash
  # create sub-shell
  
  echo $COUNT_LOCAL
  # no value

  exit

  export COUNT_GLOBAL=24
  # create global or environment variable

  echo $COUNT_GLOBAL
  # 24

  bash

  echo $COUNT_GLOBAL
  # 24

  exit

  unset COUNT_GLOBAL
  # unset variable
  ```

* ```.bashrc``` file acts as a startup file for the Bash shell.

  ```shell
  vim ~/.bashrc
  # modify file if reqd
  # for shell customization

  source ~/.bashrc
  # rerun all commands in file in current shell
  ```

* ```stdin```, ```stdout``` and ```stderr``` are three data streams used in Linux:

  * ```stdin``` - used to send info to a program
  * ```stdout``` - contains all normal output from a program
  * ```stderr``` - used to display errors

* These data streams can be redirected to other files:

  ```shell
  ls /etc/ > ~/dir-contents.txt
  # > used to redirect stdout to file

  # writing to this file again can overwrite it

  ls /tmp >> ~/dir-contents.txt
  # >> to append instead of overwrite

  head < /etc/passwd
  # < used to redirect stdin to 'head' command

  find / -name sample.txt 2> errors.txt
  # 2> used to redirect stderr to file

  find / -name sample.txt 2>/dev/null
  # redirect stderr to /dev/null to ignore errors
  # this does not print any errors

  find / -name sample.txt &> all.txt
  # redirect both stdout and stderr to same file
  ```

* Pipes can be used to connect stdout of one command to stdin of another:

  ```shell
  ls -la /etc/ | less

  ls -la /etc/ | head -n 20 | tail -n 5
  ```

* In shell, ```history``` lets us check previously executed commands; we can execute a previously executed command in the format ```!n```, where n is the history number from ```history``` output.

* ```!!``` and ```!-1``` are two shorthands to execute the last executed command.

* Command substitution can be done using backticks to execute a part of the command first in a sub-shell, then the rest of the command.

<br>

## Other Utilities

* Searching & processing text:

  ```shell
  grep bob wordlist.txt
  # search for 'bob' in file

  grep -v e wordlist.txt
  # search for words that do not have 'e'

  grep error /var/log/*.log
  # search error in log files

  grep error -B 3 -A 2 /var/log/*.log
  # -B to print lines before hit
  # -A to print lines after hit

  sort random.txt
  # used to sort contents alphabetically

  sort -nr random-numbers.txt
  # -n for numbers and -r for reverse order

  # uniq filters only adjacent duplicate lines
  sort random-words.txt | uniq
  # alphabetic, non-dupli output

  wc words.txt
  # prints lines, words and bytes in file

  grep bob words.txt | wc -l
  # count no. of occurrences
  ```

* Manipulating text:

  ```shell
  # sed, stream editor
  # processes text as stream

  sed 's/Suite/Ste/' sample.txt
  # replaces Suite by Ste
  # s for substitution
  # works for only one occurrence per line

  sed 's/Suite/Ste/g' sample.txt
  # g for global

  sed '$s/Suite/Ste/' sample.txt
  # substitutes only last match

  sed '/Suite/d' sample.txt
  # deletes all lines which contain 'Suite'

  sed '/ee/ s/Suite/Ste/g' sample.txt
  # looks for match 'ee' in line
  # if found, substitutes all occurrences of 'Suite' by 'Ste' in line

  sed 's/$/\n/g' sample.txt
  # add new line at end of line

  sed 's/$/\n/g' sample.txt | sed 's/,/\n/g' sample.txt
  # add new line at end of line, then replace commas with new lines

  # we can do this in a single command
  # by combining multiple expressions using -e

  sed -e 's/$/\n/g' -e 's/,/\n/g' sample.txt
  ```

  ```shell
  # awk, breaks each input line into separate fields
  # default delim is space

  echo first second third | awk '{print $2}'
  # second
  # space-separated words, awk prints 2nd word

  awk -F ',' '{print $1}' sample.txt
  # -F for delimiter
  # prints first field from comma separated values in each line

  awk -F ',' '{print $1}' sample.txt | awk '{print $2 "," $1}'
  # print first field from comma separated values, then reorder as last name, first name

  awk -F ',' '/Dakota/ {print NR,$1}' sample.txt
  # print first field with comma delim
  # only from lines which have 'Dakota'
  # NR prints record number or row number
  ```

  ```shell
  # tr, translate
  # replace and delete chars from stdin

  cat sample.txt | tr ',' '\t'
  # replace comma as delim by tabs

  cat sample.txt | tr 'a-z' 'A-Z'
  # lowercase to uppercase
  # we can also use sets for this

  cat sample.txt | tr '[:lower:]' '[:upper:]'
  ```

* Networking:

  ```shell
  ping google.com
  # test two-way connectivity

  ping -c 4 google.com
  # sends 4 packets

  ifconfig
  # lists network interfaces configured

  ip a
  # modern alternative to ifconfig

  ip -s link
  # provides stats

  ip help
  # for more options

  ip route
  # view routing info

  route
  # similar info as 'ip route'

  nslookup google.com
  # dns lookup

  dig google.com
  # dns lookup with more info

  dig -x 8.8.8.8
  # reverse lookup

  netstat -at
  # view open TCP connections

  netstat -lt
  # listening TCP ports
  ```

* File transfer utilities:

  ```shell
  scp file.txt 192.168.100.4:/home/bob/
  # file transfer from local system to remote system

  scp -r files 192.168.100.4:/home/bob/
  # copy directory from local to remote

  scp 192.168.100.4:/home/bob/remote-file.txt backup/
  # copy file from remote to local

  scp file.txt sally@192.168.100.4:/home/sally
  # local to remote copy for specific user
  ```

  ```shell
  # rsync only copies files from source to destination which have changed
  # better than scp

  rsync -avzh file.txt 192.168.100.4:/home/bob
  # local to remote file transfer
  # -a for archive, preserving directory, permissions
  # -v for verbose, -z for compressing data
  # -h for human readable output
  ```

* Converting text files:

  ```shell
  # each OS treats EOL and EOF in text files differently

  file sample-dos-file.txt
  # shows CRLF line terminators, for Windows

  file sample-macos-file.txt
  # CR line terminators

  unix2dos sample-unix-file.txt
  # converts Unix to DOS text format

  unix2dos sample-unix-file.txt output-file.txt
  # -n to create new file instead of modifying original

  unix2dos -c mac sample-unix-file.txt
  # converts Unix to MacOS text format

  dos2unix sample-dos-file.txt
  # converts DOS to Unix text format
  
  dos2unix -c mac sample-mac-file.txt
  # converts MacOS to Unix text format
  ```

* Common text editors include ```nano``` and ```vim```.

<br>

## Process Management

* Process info:

  ```shell
  ps
  # print all running processes for current user

  ps aux
  # shows all running processes

  ps -eH
  # -e for processes of all users
  # -H for hierarchical format

  pstree
  # easier view for process hierarchy

  top
  # real-time updated view of processes and resources consumed
  ```

* Foreground & background processes:

  * We can run only one foreground process at a time in a shell; however, we can run multiple background processes at the same time:

    ```shell
    xeyes
    # foreground process
    # this does not allow to run other commands

    xeyes &
    # background process
    ```
  
  * We can also move a running process from foreground to background, and vice-versa:

    ```shell
    xeyes
    # foreground

    # Ctrl+Z to suspend/pause process

    jobs
    # shows suspended processes

    bg
    # move job to background

    jobs
    # xeyes is now running in background

    fg
    # move job to foreground

    # for fg and bg, we can also use job id
    # in case of multiple jobs
    ```

* Managing processes:

  * A process can be in one of these states:

    * Running - CPU executing a process

    * Sleeping - waiting on a resource; when it gets the resource, it will get into running state again

    * Stopped - when stop signal is sent to running process, CPU stops executing the process

    * Terminated - cause a process to die

    * Zombie - remains of the process when it was not cleaned up after dying; does not respond to normal signals used to shut a process down

  * Processes change their states in response to signals; ```kill``` command used to send these signals to processes:

    ```shell
    kill -l
    # shows full list of signals

    # SIGHUP used to signal to process that it should reread its config

    # SIGSTOP used to stop a process from running; Ctrl+Z

    # SIGTERM is default signal sent by kill to terminate process

    # SIGKILL used if process does not respond to SIGTERM

    xeyes &
    # program running in background

    ps -ef | grep xeyes
    # shows PID of process

    kill 55092
    # SIGTERM sent to process, terminated

    kill -9 55092
    # SIGKILL can be sent as well, if process does not respond to SIGTERM

    # pkill can be used if we do not know pid
    # kills any process which matches the criteria

    pkill xeyes
    # kills multiple instances of program

    sleep 5
    # pauses execution in shell for some time, adds delays
    ```

* Scheduling processes:

  ```shell
  less /etc/crontab
  # contains processes scheduled at system level

  crontab -e
  # personal crontab file

  # follow format 'm h dom mon dow  command'
  
  5 1 2 * * touch /home/bob/cron/crontab-ran.txt
  # runs the command at 1:05 every second day of each month

  */5 * * * * touch /home/bob/cron/crontab-ran.txt
  # runs the command every 5 minutes

  crontab -l
  # prints crontab file contents

  crontab -r
  # deletes cronjobs
  ```

  ```shell
  # init.d used to run scripts at system bootup

  ls -la /etc/init.d
  # view scripts running at startup

  ls -la /etc/rc*.d
  # shows different run-levels
  ```

<br>

## Regex and Scripting

* Searching with Regex:

  * Regular expressions (regex) can be used to define complex pattern matching rules.

  * Online tools like [regexr](https://regexr.com/) and [regex101](https://regex101.com/) can be used to build & understand regex.

  * primary components of regex:

    * character classes
    * quantifiers and alternation
    * groups
    * anchors

  * For example, regex to find numbers >= 42:

    ```/^4[2-9]|[5-9]\d|[1-9]\d{2,}$/gm```

  * We can use regex with ```grep``` to search files:

    ```shell
    grep -E '^4[2-9]|[5-9]\d|[1-9]\d{2,}$' numbers.txt
    # this regex does not work as it contains the \d shorthand for digits
    # we have to use another form

    grep -E '^4[2-9]|[5-9][0-9]|[1-9][0-9]{2,}$' numbers.txt
    # prints all matches
    ```

* Replacing with Regex:

  * We can reference the entire matched text using ```$&```

  * To address specific parts of the matched text, we can use parentheses in regex to group these parts, and use ```$n``` to refer the part, where n is the group number, starting from 1.

* Scripting basics:

  * Bash shell scripts - series of Bash commands stored in a file; can be executed by simply running the script.

  * Hello world script:

    ```shell
    #!/bin/bash

    # comment
    echo "Hello world"
    ```

  * We can run the script using the command ```bash helloworld.sh```; another way is to run ```chmod +x helloworld.sh``` to make it an executable and then run ```./helloworld.sh```

  * Script to run basic commands:

    ```shell
    #!/bin/bash

    # execute whoami
    user=$(whoami)

    # hostname
    hostname = $(hostname)

    # current working directory
    directory=$(pwd)

    echo "User=[$user] Host=[$hostname] Current working dir=[$directory]"

    echo "Contents of current working directory: "
    ls
    ```

* Control structures:

  ```shell
  #!/bin/bash
  
  if [[ -d /etc/ ]]; then
    echo /etc/ is indeed a directory
  fi

  # Check to see if a file exists
  if [[ -e sample.txt ]]; then
    echo The file sample.txt exists
  else
    echo The file sample.txt does NOT exist
  fi

  # Check a variable value
  TEST_VAR="test"
  if [[ $TEST_VAR == "test" ]]; then
    echo TEST_VAR has a value of "test"
  elif [[ $TEST_VAR == "again" ]]; then
    echo TEST_VAR has a value of "again"
  else
    echo TEST_VAR has an unknown value
  fi
  ```

  ```shell
  #!/bin/bash

  # Create some variables
  x=1
  echo x=["$x"]
  y=2
  echo y=["$y"]
  z=2
  echo z=["$z"]


  # Perform some comparisons
  # Numeric: Not equals
  if [[ "$x" -ne "$y" ]]; then
    echo ["$x"] ne ["$y"]
  fi

  # Numeric: Equals
  if [[ "$y" -eq "$z" ]]; then
    echo ["$y"] eq ["$z"]
  fi

  # Numeric: Greater than
  if [[ "$y" -gt "$x" ]]; then
    echo ["$y"] gt ["$x"]
  fi

  # Numeric: Greater than or equal to
  if [[ "$y" -ge "$z" ]]; then
    echo ["$y"] ge ["$z"]
  fi

  # Numeric: Less than
  if [[ "$x" -lt "$y" ]]; then
    echo ["$x"] lt ["$y"]
  fi

  # Numeric: Less than or equal to
  if [[ "$y" -le "$z" ]]; then
    echo ["$y"] le ["$z"]
  fi

  # Create some variables
  a="A"
  echo a=["$a"]
  b="B"
  echo b=["$b"]
  anotherA="A"
  echo anotherA=["$anotherA"]

  # Perform some comparisons
  # String: Equals
  if [[ "$a" == "$anotherA" ]]; then
    echo ["$a"] "==" ["$anotherA"]
  fi

  # String: Not equals
  if [[ "$a" != "$b" ]]; then
    echo ["$a"] "!=" ["$b"]
  fi

  # String: Less than
  if [[ "$a" < "$b" ]]; then
    echo ["$a"] "<" ["$b"]
  fi

  # String: Greater than
  if [[ "$b" > "$a" ]]; then
    echo ["$b"] ">" ["$a"]
  fi
  ```

  ```shell
  #!/bin/bash

  # Switch off of the first command line argument
  case $1 in
  [1-3])
    message="Argument is between 1 and 3 inclusive"
    ;;
  [4-6])
    message="Argument is between 4 and 6 inclusive"
    ;;
  [7-9])
    message="Argument is between 7 and 9 inclusive"
    ;;
  1[0-9])
    message="Argument is between 10 and 19 inclusive"
    ;;
  *)
    message="I don't understand the argument or it is missing"
    ;;
  esac

  echo $message
  ```

* Loops:

  ```shell
  #!/bin/bash

  echo For loops

  # Iterate through the numbers 1 through 5 and print them out
  echo Print out a hard-coded sequence
  for i in 1 2 3 4 5; do
      echo Index=[$i]
  done

  # Same as above
  echo Print out a generated sequence
  for i in {1..5}; do
      echo Index=[$i]
  done

  # Same as above
  # Double parenthesis are used since we are doing arithmetic
  echo Print out a generated sequence using the 3-expression format
  for(( i=1; i<=5; i++ ))
  do
      echo Index=[$i]
  done

  # Print out the last line of each shell script in the current directory
  echo Print out the last line of each shell script
  for FILE in *.sh
  do
      echo ===
      echo File=[$FILE]
      tail -n 1 $FILE
  done

  echo ''

  # While loop example

  echo While loop

  echo Executing a while loop to countdown to blastoff
  counter=5
  while [[ $counter -gt 0 ]]; do
      echo Countdown [$counter]
      counter=$(($counter - 1))
  done
  echo Blastoff
  ```

  ```shell
  #!/bin/bash

  # Processing command line arguments

  # What is the name of the executed script?
  echo Name of script [$0]

  # How many were provided?
  echo Command line argument count [$#]

  # Iterate through each argument
  for arg in $@; do
    echo Argument [$arg]
  done

  # Display all the arguments as a string
  echo All arguments [$*]

  # Use parenthesis for arguments with numbers 10 or larger
  if [ "${12}" != "" ]; then
    echo Argument 12 is [${12}]
    echo Argument 12 is NOT [$12]
  fi
  ```

