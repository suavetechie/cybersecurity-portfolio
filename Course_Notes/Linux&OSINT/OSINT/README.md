# Open-Source Intelligence (OSINT) Fundamentals

**Notes for the Open-Source Intelligence (OSINT) Fundamentals Course:**

## Topics:

1. [Introduction](#Introduction)
2. [OSINT](#OSINT)
3. [Tools](#Tools)

<br>

## Introduction

* OSINT (Open-source intelligence) - methodology for collecting, analyzing and making decisions about publicly available data, used in an intelligence context.

* Intel lifecycle:

  * Planing & direction
  * Collection (OSINT)
  * Processing & exploitation
  * Analysis & production
  * Dissemination & integration

* Sock puppet accounts refer to fake online identities; for OSINT, it is used with respect to investigation purposes.

* Resources for starting with sock puppets:

  * [Creating Sock Puppet for OSINT Investigation](https://web.archive.org/web/20210622071223/https://jakecreps.com/sock-puppets/)
  * [The Art of the Sock](https://www.secjuice.com/the-art-of-the-sock-osint-humint/)
  * [Process of setting up anonymous sockpuppet accounts](https://www.reddit.com/r/OSINT/comments/dp70jr/my_process_for_setting_up_anonymous_sockpuppet/)

<br>

## OSINT

1. [Search Engine OSINT](#search-engine-osint)
2. [Image OSINT](#image-osint)
3. [Email OSINT](#email-osint)
4. [Password OSINT](#password-osint)
5. [Username OSINT](#username-osint)
6. [People OSINT](#people-osint)
7. [Social Media OSINT](#social-media-osint)
8. [Website OSINT](#website-osint)
9. [Business OSINT](#business-osint)
10. [Wireless OSINT](#wireless-osint)

### Search Engine OSINT

* We can use multiple search engines, such as [Google](https://www.google.com/), [Bing](https://www.bing.com/), [Yandex](https://yandex.com/) and [DuckDuckGo](https://duckduckgo.com/) to conduct OSINT.

* We can use advanced search techniques for these search engines:

  * [Google](https://www.googleguide.com/print/adv_op_ref.pdf)
  * [Bing](https://www.bruceclay.com/blog/bing-google-advanced-search-operators/)
  * [DuckDuckGo](https://help.duckduckgo.com/duckduckgo-help-pages/results/syntax/)

* For example, we can search for subdomains on Google:

  ```site:tesla.com -www```

### Image OSINT

* We can reverse-search images using platforms such as:

  * [Google Image Search](https://images.google.com/)
  * [Yandex](https://yandex.com/)
  * [TinEye](https://tineye.com)
  * [DupliChecker](https://www.duplichecker.com/reverse-image-search.php)

* We can use websites to view EXIF data or metadata; alternatively we can use tools such as ```exiftool```.

* For physical location OSINT, we can use Google Map's features such as 'satellite view' and 'street view', and check the location surroundings.

* For geographical OSINT, we have to [extract distinct features from the image](https://somerandomstuff1.wordpress.com/2019/02/08/geoguessr-the-top-tips-tricks-and-techniques/) and narrow down the region before attempting to reverse-search the image.

### Email OSINT

* Websites:

  * [Hunter.io](https://hunter.io/)
  * [Phonebook.cz](https://phonebook.cz/)
  * [VoilaNorbert](https://www.voilanorbert.com/)
  * [Email Hippo](https://tools.emailhippo.com/)
  * [Email Checker](https://email-checker.net/)
  * [Clearbit Connect](https://chrome.google.com/webstore/detail/clearbit-connect-supercha/pmnhcgfcafcnkbengdcanjablaabjplo?hl=en)

### Password OSINT

* Online platforms such as [Dehashed](https://dehashed.com/) can be used for hunting breached passwords with the help of other fields like email, username, name, string, etc.

* Other platforms that check for breached passwords and leaks include [LeakCheck](https://leakcheck.io/), [SnusBase](https://snusbase.com/) and [HaveIBeenPwned](https://haveibeenpwned.com/).

### Username OSINT

* Websites:

  * [NameChk](https://namechk.com/)
  * [WhatsMyName](https://whatsmyname.app/)
  * [NameCheckup](https://namecheckup.com/)

### People OSINT

* Websites:

  * [WhitePages](https://www.whitepages.com/)
  * [Webmii](https://webmii.com/)
  * [PeekYou](https://www.peekyou.com/)
  * [411](https://www.411.com/)
  * [Spokeo](https://www.spokeo.com/)
  * [That'sThem](https://thatsthem.com/)
  * [Voter Records (only USA)](https://www.voterrecords.com/)

* Hunting phone numbers:

  * [TrueCaller](https://www.truecaller.com/)
  * [CallerID Test](https://calleridtest.com/)
  * [Infobel](https://www.infobel.com/en/india)

* We can also search for other related info such as birthdates and resumes.

### Social Media OSINT

* Twitter:

  * [Advanced search](https://twitter.com/search-advanced)
  * [Social Bearing](https://socialbearing.com/)
  * [Twitonomy](https://www.twitonomy.com/)
  * [Sleeping Time](http://sleepingtime.org/)
  * [Tweetbeaver](https://tweetbeaver.com/)
  * [Spoonbill.io](http://spoonbill.io/)
  * [Tinfoleak](https://tinfoleak.com/)
  * [TweetDeck](https://tweetdeck.twitter.com/)

* Facebook:

  * [Sowsearch](https://www.sowsearch.info/)
  * [IntelligenceX](https://intelx.io/tools?tab=facebook)

* Instagram:

  * [Code of a Ninja](https://www.codeofaninja.com/tools/find-instagram-user-id/)
  * [ImgInn](https://imginn.com/)

* Snapchat:

  * [Snapchat Maps](https://map.snapchat.com)

### Website OSINT

* Online tools:

  * [BuiltWith](https://builtwith.com/)
  * [Domain Dossier](https://centralops.net/co/)
  * [DNSlytics](https://dnslytics.com/reverse-ip)
  * [SpyOnWeb](https://spyonweb.com/)
  * [VirusTotal](https://www.virustotal.com/)
  * [Visual Ping](https://visualping.io/)
  * [Back Link Watch](http://backlinkwatch.com/index.php)
  * [View DNS](https://viewdns.info/)

* Other tools:

  * [Pentest-Tools Subdomain Finder](https://pentest-tools.com/information-gathering/find-subdomains-of-domain#)
  * [crt.sh](https://crt.sh/)
  * [Shodan](https://www.shodan.io/)
  * [Wayback Machine](https://web.archive.org/)

### Business OSINT

* Websites:

  * [LinkedIn](https://linkedin.com)
  * [OpenCorporates](https://opencorporates.com/)
  * [AI HIT](https://www.aihitdata.com/)

### Wireless OSINT

* [WiGLE](https://wigle.net/) is used for wireless networks OSINT.

<br>

## Tools

1. [OSINT Tools](#osint-tools)
2. [OSINT Automation](#osint-automation)
3. [Report Writing](#report-writing)

### OSINT Tools

* [Trace Labs OSINT VM](https://www.tracelabs.org/initiatives/osint-vm) is used for the setup.

* Image and location OSINT:

```shell
sudo apt install libimage-exiftool-perl
#install exiftool

exiftool dog.jpg
#prints metadata, location info
```

* Hunting emails & breached data:

```shell
theHarvester --help
#tool for hunting data

theHarvester -d tesla.com -b all -l 500
#search on all browsers, limiting to 500 searches

#this gives us subdomains, emails
```

```shell
h8mail -t shark@tesla.com -bc "/opt/breach-parse/BreachCompilation/" -sk
#similar to theHarvester tool
#needs API keys for services
```

* Username and account OSINT:

```shell
whatsmyname -u thecybermentor

sherlock thecybermentor
```

* Phone number OSINT:

```shell
phoneinfoga --help

phoneinfoga scan -n 14082492815

phoneinfoga serve -p 8080
#hosts a web interface
#we can scan phone numbers here as well
```

* Social media OSINT:

```shell
#upgrade twint
pip3 install --upgrade -e git+https://github.com/twintproject/twint.git@origin/master#egg=twint

pip3 install --upgrade aiohttp_socks

twint -u cybermentor
#scrapes tweets for twitter user

twint -u cybermentor -s dog
#-s for string in tweet

#we can download and use other osint tools as well
```

* Website OSINT:

```shell
#we can use Wappalyzer extension in browser

whois tesla.com
```

```shell
#config & install a few tools

#in root shell, as sudo

nano ~/.bashrc
#add following lines to the file (uncomment it)
#export GOPATH=$HOME/go
#export GOROOT=/usr/lib/go
#export PATH=$PATH:$GOROOT/bin:$GOPATH/bin

source ~/.bashrc
#enable changes

#install the tools
#subfinder, assetfinder, httprobe, amass, gowitness
```

```shell
subfinder -d tesla.com
#finds subdomains

assetfinder tesla.com | grep tesla.com | sort -u
#finds related websites

amass enum -d tesla.com
#enumerate using amass
```

* OSINT frameworks:

```shell
recon-ng

#inside framework
marketplace search
#search for tools

marketplace install hackertarget

modules load hackertarget

info
#see info for module

options set SOURCE tesla.com

run
#runs the module

show hosts
#tabular form

back
#exit module

#install another module
marketplace install profiler

modules load profiler

info

options set SOURCE thecybermentor

run
#checks for usernames

show profiles

back

#maltego is another osint framework that can be used
```

### OSINT Automation

```shell
#!/bin/bash

#automation for recon tool
#checks whois and find subdomains
#screenshots of alive subdomains

domain=$1
#first argument (input)

#colors
RED="\033[1;31m"
RESET="\033[0m"

#folder structure

info_path=$domain/info
subdomain_path=$domain/subdomains
screenshot_path=$domain/screenshots

if [ ! -d "$domain" ];then
    mkdir $domain
fi

if [ ! -d "$info_path" ];then
    mkdir $info_path
fi

if [ ! -d "$subdomain_path" ];then
    mkdir $subdomain_path
fi

if [ ! -d "$screenshot_path" ];then
    mkdir $screenshot_path
fi

#using colored output
echo -e "${RED} [+] Using whois...${RESET}"
whois $domain > $info_path/whois.txt

echo -e "${RED} [+] Checking subdomains...${RESET}"
subfinder -d $domain > $subdomain_path/found.txt

echo -e "${RED} [+] Running assetfinder...${RESET}"
assetfinder $domain | grep $domain >> $subdomain_path/found.txt

#echo -e "${RED} [+] Running amass. This will take a while...${RESET}"
#amass enum -d $domain >> $subdomain_path/found.txt

echo -e "${RED} [+] Checking alive subdomains...${RESET}"
cat $subdomain_path/found.txt | grep $domain | sort -u | httprobe -prefer-https | grep https | sed 's/https\?:\/\///' | tee -a $subdomain_path/alive.txt
#checks for alive subdomains from found.txt
#and strips the 'https' part for gowitness to work
#tee prints to terminal and saves to file as well

echo -e "${RED} [+] Screenshots of alive domains...${RESET}"
gowitness file -f $subdomain_path/alive.txt -P $screenshot_path/ --no-http
```

### Report Writing

* Key components of OSINT report:

  * Summary
  * Key findings, artefacts
  * Personal info, usernames, emails
  * Technical evidence (detailed)

