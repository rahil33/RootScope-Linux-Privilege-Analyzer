# RootScope Linux Privilege Report

Generated: 2026-06-25 01:27:11.104690

# SYSTEM ENUMERATION


## Hostname

kali



## Operating System

Linux-6.18.12+kali-amd64-x86_64-with-glibc2.42



## Kernel Version

6.18.12+kali-amd64



## Current User

rahil




## User Information

uid=1000(rahil) gid=1000(rahil) groups=1000(rahil),4(adm),20(dialout),24(cdrom),25(floppy),27(sudo),29(audio),30(dip),44(video),46(plugdev),100(users),101(netdev),102(scanner),112(bluetooth),117(lpadmin),119(wireshark),123(vboxsf),124(kaboxer)



# USER ANALYSIS


## Current Privileges

Matching Defaults entries for rahil on kali:
    env_reset, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin, use_pty

User rahil may run the following commands on kali:
    (ALL : ALL) ALL




## System Users

root
daemon
bin
sys
sync
games
man
lp
mail
news
uucp
proxy
www-data
backup
list
irc
_apt
nobody
systemd-network
dhcpcd
tss
strongswan
systemd-timesync
_gophish
iodine
messagebus
tcpdump
miredo
_rpc
statd
redis
mosquitto
redsocks
stunnel4
sshd
dnsmasq
Debian-snmp
mysql
sslh
avahi
speech-dispatcher
_gvm
postgres
usbmux
cups-pk-helper
nm-openvpn
inetsim
pipewire
nm-openconnect
saned
geoclue
lightdm
polkitd
rtkit
colord
pcscd
rahil
_juice




## Groups

rahil adm dialout cdrom floppy sudo audio dip video plugdev users netdev scanner bluetooth lpadmin wireshark vboxsf kaboxer



# PRIVILEGE ESCALATION CHECKS


## SUID Binaries

None



## Writable Directories

/run/user/1000
/run/user/1000/gvfs
/run/user/1000/gvfsd
/run/user/1000/at-spi
/run/user/1000/dconf
/run/user/1000/dbus-1
/run/user/1000/dbus-1/services
/run/user/1000/gcr
/run/user/1000/speech-dispatcher
/run/user/1000/pulse




## Cron Jobs

# /etc/crontab: system-wide crontab
# Unlike any other crontab you don't have to run the `crontab'
# command to install the new version when you edit this file
# and files in /etc/cron.d. These files also have username fields,
# that none of the other crontabs do.

SHELL=/bin/sh
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

# Example of job definition:
# .---------------- minute (0 - 59)
# |  .------------- hour (0 - 23)
# |  |  .---------- day of month (1 - 31)
# |  |  |  .------- month (1 - 12) OR jan,feb,mar,apr ...
# |  |  |  |  .---- day of week (0 - 6) (Sunday=0 or 7) OR sun,mon,tue,wed,thu,fri,sat
# |  |  |  |  |
# *  *  *  *  * user-name command to be executed
17 *	* * *	root	cd / && run-parts --report /etc/cron.hourly
25 6	* * *	root	test -x /usr/sbin/anacron || { cd / && run-parts --report /etc/cron.daily; }
47 6	* * 7	root	test -x /usr/sbin/anacron || { cd / && run-parts --report /etc/cron.weekly; }
52 6	1 * *	root	test -x /usr/sbin/anacron || { cd / && run-parts --report /etc/cron.monthly; }
#




## Capabilities

/usr/bin/dumpcap cap_net_admin,cap_net_raw=eip
/usr/bin/fping cap_net_raw=ep
/usr/lib/nmap/nmap cap_net_bind_service,cap_net_admin,cap_net_raw=eip
/usr/lib/x86_64-linux-gnu/gstreamer1.0/gstreamer-1.0/gst-ptp-helper cap_net_bind_service,cap_net_admin,cap_sys_nice=ep


