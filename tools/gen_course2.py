"""Generate course2-networks' question files and practice output into BOTH repos (deterministic).

    python tools/gen_course2.py ../MiloCyberCourse

Same format as gen_course01.py. All command output in here is made up: the public addresses are from the ranges reserved for
documentation (192.0.2.x, 198.51.100.x, 203.0.113.x) and the names end in example.com, example.org or .example.
Re-running it overwrites these files, so run it only on upstream, never on a learner's fork.
"""
import sys
from ipaddress import ip_address, ip_network
from pathlib import Path

from gen_course01 import SOL, answers_file, write

COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SOL.parent / "MiloCyberCourse"
C = "courses/course2-networks"

# 2m: a hotel cuts one /24 into four /26 pieces. The answers are calculated.
HOTEL = "10.20.5.0/24"
PIECES = dict(zip("ABCD", ip_network(HOTEL).subnets(new_prefix=26)))
HOTEL_USE = {"A": "office", "B": "guests", "C": "cameras", "D": "nothing yet"}
HOTEL_DEVICES = {"front-desk": "10.20.5.20", "printer": "10.20.5.61", "tablet-12": "10.20.5.101", "cam-door": "10.20.5.70",
                 "cam-pool": "10.20.5.140", "cam-garage": "10.20.5.190"}


def piece_of(device: str) -> str:
    return next(p for p, net in PIECES.items() if ip_address(HOTEL_DEVICES[device]) in net)


def together(a: str, b: str, prefix: int) -> str:
    return "yes" if ip_address(HOTEL_DEVICES[b]) in ip_network(f"{HOTEL_DEVICES[a]}/{prefix}", strict=False) else "no"


MISPLACED = [d for d in HOTEL_DEVICES if d.startswith("cam-") and HOTEL_USE[piece_of(d)] != "cameras"]
assert len(MISPLACED) == 1 and together("printer", "cam-door", 24) == "yes"

FILES = {
    "2a_what_is_a_network/answers.txt": [
        ("q1", "You read the news in your browser. Which one is the CLIENT?\n  a) the news company's computer   b) your browser   c) the router   d) the news article", "b", "The idea, part 1: the client asks."),
        ("q2", "And what is a server?\n  a) any big computer   b) a program (or the computer it runs on) that waits for requests and answers them   c) a website's logo   d) the cable to the internet", "b", "The idea, part 1: it's about the role, not the size."),
        ("q3", "Your laptop prints on the printer in the next room, over Wi-Fi. The internet is down. Can that work?\n  a) yes: both are on the local network   b) no: printing needs the internet", "a", "The idea, part 2: the LAN works without the internet."),
        ("q4", "Which device connects your home network to the internet?", "router | the router | a router", "The idea, part 2."),
        ("q5", "\"The Wi-Fi is on, but no website opens.\" What does that tell you?\n  a) nothing works at all   b) you may well be connected to the router, while the router isn't connected to the internet   c) the laptop is broken   d) all websites are down", "b", "The idea, part 3: Wi-Fi is only the first hop."),
        ("q6", "Which one connects devices INSIDE one network, with cables?\n  a) a switch   b) a web server   c) a browser   d) the cloud", "a", "The idea, part 2: a switch connects inside, a router connects networks."),
    ],
    "2b_ip_addresses/answers.txt": [
        ("q1", "Open ipconfig.txt. What is this computer's IPv4 address?", "192.168.1.23", "Look for the line \"IPv4 Address\"."),
        ("q2", "And the address of its router? (Windows calls it the Default Gateway.)", "192.168.1.1", "The line \"Default Gateway\"."),
        ("q3", "Which one is a PRIVATE address?\n  a) 203.0.113.9   b) 10.0.0.5   c) 198.51.100.7   d) 8.8.8.8", "b", "The idea, part 2: the three private ranges."),
        ("q4", "Private or public: 172.20.1.4", "private", "The idea, part 2: 172.16 up to 172.31 is private."),
        ("q5", "Private or public: 172.40.1.4", "public", "The idea, part 2: the private range stops at 172.31."),
        ("q6", "What is 127.0.0.1?\n  a) the router   b) this computer itself   c) the internet provider   d) an error", "b", "The idea, part 3."),
        ("q7", "Which of these can't be an IPv4 address?\n  a) 10.0.0.255   b) 192.168.300.1   c) 1.1.1.1   d) 172.16.0.9", "b", "The idea, part 1: each number goes from 0 to 255."),
        ("q8", "Your PC says it's 192.168.1.23, but a website says you're 203.0.113.45. Why?\n  a) one of them is wrong   b) the website sees your router's public address   c) you were hacked   d) the website is in another country", "b", "The idea, part 2: the router uses its own public address on the internet."),
    ],
    "2c_same_network/answers.txt": [
        ("q1", "Your PC is 192.168.1.23 with mask 255.255.255.0. Which computer is on the same network?\n  a) 192.168.2.23   b) 192.168.1.200   c) 10.0.1.23   d) 203.0.113.23", "b", "The idea, part 1: the first three numbers have to match."),
        ("q2", "How do you write the mask 255.255.255.0 in the short way?\n  a) /8   b) /16   c) /24   d) /32", "c", "The idea, part 1."),
        ("q3", "Look at devices.txt. Which device got NO address from DHCP? (its name)", "tablet", "The idea, part 3: look for an address that starts with 169.254."),
        ("q4", "Look at devices.txt. Which device is on a different network than the others, but has a normal address? (its name)", "camera", "Compare the first three numbers."),
        ("q5", "Your PC wants to reach 203.0.113.80. Where does it send the data first?\n  a) straight to 203.0.113.80   b) to the default gateway   c) to every computer   d) to 127.0.0.1", "b", "The idea, part 2: anything outside your network goes to the gateway."),
        ("q6", "What does DHCP do?\n  a) it encrypts your data   b) it gives a device its address and settings by itself   c) it blocks attackers   d) it turns names into addresses", "b", "The idea, part 3."),
        ("q7", "The mask is 255.255.0.0 (/16). Are 10.5.1.9 and 10.5.200.9 on the same network? (yes or no)", "yes", "With /16, only the first two numbers have to match."),
        ("q8", "Why would a company put its security cameras on a different network than its office PCs?\n  a) cameras need faster internet   b) if a camera is broken into, the attacker isn't on the same network as the PCs   c) there are too few addresses   d) it looks tidier", "b", "The idea, part 4: separating limits the damage."),
    ],
    "2d_dns/answers.txt": [
        ("q1", "What does DNS do?\n  a) it makes websites faster   b) it finds the address that belongs to a name   c) it hides your address   d) it sends the web page", "b", "The idea, part 1."),
        ("q2", "Open lookup-ok.txt. Which address belongs to www.example.com there?", "203.0.113.80", "The idea, part 2: the second block is the answer, the first block is the DNS server."),
        ("q3", "In the same file: what is the address of the DNS SERVER that answered?", "192.168.1.1", "The idea, part 2: the first block."),
        ("q4", "Open lookup-fails.txt. What is wrong in the first lookup?\n  a) the internet is down   b) the name doesn't exist: it was mistyped   c) the DNS server is broken   d) the website is down", "b", "Read the name letter by letter. The DNS server did answer: Non-existent domain."),
        ("q5", "And in the second lookup?\n  a) the name doesn't exist   b) the DNS server doesn't answer   c) the website is down   d) nothing is wrong", "b", "timed out: nobody answered."),
        ("q6", "In login.shop.example.com, which part has its owner registered?\n  a) login   b) shop   c) example.com   d) login.shop", "c", "The idea, part 3: read a name from the right."),
        ("q7", "A link goes to   paypal.com.account-check.example   Whose website is that?\n  a) PayPal's   b) whoever owns account-check.example", "b", "The idea, part 3: from the right, up to the first /. Everything before that can be made up."),
        ("q8", "DNS is down, but you know a server's IP address. Can you still reach that server? (yes or no)", "yes", "The idea, part 1: DNS only finds the address. If you have it, you don't need DNS."),
    ],
    "2e_ports/answers.txt": [
        ("q1", "What does a port number tell the computer?\n  a) how fast the network is   b) which program the data is for   c) where the building is   d) the user's name", "b", "The idea, part 1."),
        ("q2", "Which port does HTTPS normally use?", "443 | port 443", "The idea, part 1: the table."),
        ("q3", "Start the practice server and run the netstat command from Try it. In which STATE is port 8080?", "listening | listen", "Try it, step 2. The word in the State column."),
        ("q4", "In netstat.txt, which PID is listening on port 3389 (Remote Desktop)?", "1184", "The last column of the line with :3389."),
        ("q5", "In netstat.txt, one program is connected to 203.0.113.80 on port 443. What is it doing, most likely?\n  a) printing   b) talking to a website   c) sending e-mail   d) nothing", "b", "443 is HTTPS."),
        ("q6", "Which one checks that everything arrived, and sends it again if not?\n  a) TCP   b) UDP", "a", "The idea, part 3."),
        ("q7", "Which one fits a video call best, where old data is useless anyway?\n  a) TCP   b) UDP", "b", "The idea, part 3."),
        ("q8", "Why does a security person want few listening ports?\n  a) ports cost money   b) every listening program is a door someone can knock on   c) Windows allows only 10   d) it's quieter", "b", "The idea, part 2."),
    ],
    "2f_http/answers.txt": [
        ("q1", "Start the practice server and open http://localhost:8080/news in your browser. What is the code word?", "harvest", "Your turn, step 1."),
        ("q2", "Run   curl.exe -i http://localhost:8080/   One response HEADER has a code word. Which word?", "lighthouse", "Look for the line X-Code-Word, above the empty line."),
        ("q3", "The page's HTML has a comment that the browser doesn't show. What is the code word in it?", "teapot", "Look between <!-- and --> in curl's output, or right-click the page and choose View page source."),
        ("q4", "Which status code do you get for http://localhost:8080/staff-only ?", "403", "Run curl.exe -i on it and read the first line."),
        ("q5", "And for a page that doesn't exist, like http://localhost:8080/nothing ?", "404", "Try it with curl.exe -i."),
        ("q6", "Ask for http://localhost:8080/old-news with curl.exe -i. To which path does the server send you?", "/news", "The Location header."),
        ("q7", "A website gives status 500. Whose problem is it, most likely?\n  a) yours: you typed something wrong   b) the server's   c) your Wi-Fi's   d) DNS", "b", "The idea, part 3: 4xx is about the request, 5xx is about the server."),
        ("q8", "In   https://shop.example.com/cart?item=42   which part is the path?", "/cart | cart", "The idea, part 1: after the host name, before the ?."),
        ("q9", "/robots.txt says   Disallow: /staff-only   Does that protect the page?\n  a) yes, it's locked   b) no: it's only a polite request to search engines, and it even tells everyone the page exists", "b", "Hiding isn't protecting. Here it's the 403 that protects."),
    ],
    "2g_https/answers.txt": [
        ("q1", "You log in on a website over plain HTTP, on a cafe's Wi-Fi. What could someone on that network see?\n  a) nothing   b) only the website's name   c) your password", "c", "The idea, part 1: HTTP is readable for everyone it passes."),
        ("q2", "And over HTTPS?\n  a) your password   b) roughly which site you visit, but not what you send or read   c) everything", "b", "The idea, part 1."),
        ("q3", "Open certificate.txt. Which name is this certificate for?", "www.example.com", "The line \"Issued to\"."),
        ("q4", "Who vouches for it? (the name behind \"Issued by\")", "example trust ca", "The line \"Issued by\"."),
        ("q5", "Today is 2026-12-01. Is this certificate still valid? (yes or no)", "no", "Look at the \"Valid to\" date."),
        ("q6", "https://paypa1-login.example has a perfectly valid certificate. Is the site safe?\n  a) yes: the lock says so   b) not necessarily: the certificate only proves you're really talking to paypa1-login.example", "b", "The idea, part 3: a scammer can get a certificate for their own name too."),
        ("q7", "Your browser warns: \"Your connection is not private\", on your bank's site. What do you do?\n  a) click through it   b) stop, check the address and the network, and don't log in   c) turn off the browser's warnings", "b", "The idea, part 3."),
    ],
    "2h_firewalls/answers.txt": [
        ("q1", "What does a firewall do?\n  a) it removes viruses   b) it allows or blocks network traffic, by rules   c) it encrypts traffic   d) it speeds up the network", "b", "The idea, part 1."),
        ("q2", "Use the rules in rules.txt. Someone on the internet connects to the web server on port 443. Allow or block?", "allow", "Rule 1 matches."),
        ("q3", "Someone on the internet connects to port 3389 (Remote Desktop). Allow or block?", "block", "Go down the list: which is the first rule that matches?"),
        ("q4", "A PC in the office (192.168.1.50) connects to port 3389. Allow or block?", "allow", "Rule 2 matches first, and then the firewall stops looking."),
        ("q5", "Someone on the internet connects to port 23. No rule names that port. Allow or block?", "block", "The last rule matches everything that's left."),
        ("q6", "Somebody moves rule 4 to the top of the list. What happens?\n  a) nothing changes   b) everything is blocked   c) everything is allowed   d) only the web works", "b", "The idea, part 2: the first match wins."),
        ("q7", "A firewall allows port 443, and the website on it has a security hole. Does the firewall stop an attack on that hole?\n  a) yes   b) usually not: the attack comes in through the port that's allowed", "b", "The idea, part 3."),
        ("q8", "Windows asks whether a program you've never heard of may accept connections. What's the best answer?\n  a) allow it, so everything works   b) don't allow it, and first find out what it is", "b", "The idea, part 3: no harm in saying no first. You can allow it later."),
    ],
    "2l_wifi/answers.txt": [
        ("q1", "At home you have WPA3. You open a page with plain   http://   . Where could somebody still read it?\n  a) nowhere: WPA3 encrypts it   b) between the laptop and the router   c) anywhere after the router, on its way over the internet", "c", "The idea, part 1: look at the picture, and at where the Wi-Fi's encryption stops."),
        ("q2", "All your devices can do everything. Which setting do you choose for your Wi-Fi: open, WEP, WPA2 or WPA3?", "wpa3 | wpa 3 | wpa3-personal", "The idea, part 2: the table."),
        ("q3", "Open router.txt. Which line lets anybody who is on the Wi-Fi change every other setting? (Write its number, like s1.)", "s6", "The idea, part 3: who is the administrator of the router?"),
        ("q4", "And which line should be switched on, because patients want Wi-Fi in the waiting room?", "s5", "The idea, part 3: visitors don't belong on the same network as the office."),
        ("q5", "And which line means that the router probably has holes that everybody can read about?", "s7", "The idea, part 3: what does an old router have?"),
        ("q6", "Look at networks.txt. You're in Cafe Harvest, with its sign in front of you. Which network do you join? (Write its number, like n1.)", "n4", "The idea, part 4: compare the name AND the security with what the sign says. A strong signal proves nothing."),
        ("q7", "You're on a cafe's Wi-Fi, and your mailbox suddenly gives a certificate warning. What do you do?\n  a) continue: cafes are always like that   b) stop, and use your phone's own connection   c) type the password quickly, and then leave", "b", "The idea, part 4: the first of the four habits."),
        ("q8", "A small office has one Wi-Fi password for everybody. A colleague leaves after an argument. What has to happen?\n  a) nothing: the laptop was handed in   b) hide the network's name   c) change the Wi-Fi password, and enter it again on every device", "c", "The idea, part 2: the last lines are about somebody who leaves."),
    ],
    "2m_subnets/answers.txt": [
        ("q1", "A /26 has 64 addresses. How many does a /27 have? (All of them, the first and the last too.)", str(ip_network("10.0.0.0/27").num_addresses), "The idea, part 1: what happens to the size with one more after the slash?"),
        ("q2", "How many places does a /25 have for devices, the router included?", str(ip_network("10.0.0.0/25").num_addresses - 2), "The idea, part 3: two addresses of each piece aren't for devices."),
        ("q3", "Open hotel.txt. In which piece is tablet-12: A, B, C or D?", piece_of("tablet-12"), "The idea, part 2: find the biggest starting number that isn't bigger than the last number of the address."),
        ("q4", "In hotel.txt: are the printer and cam-door on the same network? (yes or no)", together("printer", "cam-door", 26), "The idea, part 2: find the piece of each one. Being close isn't enough."),
        ("q5", "One camera has an address in the wrong piece. Which one? (its name)", MISPLACED[0], "The idea, part 2: which piece is for cameras, and where does it start and stop?"),
        ("q6", "What is the LAST address of piece C, the broadcast address? (Write the whole address.)", str(PIECES["C"].broadcast_address), "The idea, part 3: it comes just before the start of the next piece."),
        ("q7", "Suppose the hotel had used /25 instead. Would front-desk and tablet-12 be on the same network? (yes or no)", together("front-desk", "tablet-12", 25), "The idea, part 2: where do the two pieces of a /25 start?"),
        ("q8", "The hotel expects 90 devices of guests at the same time. What is the smallest piece that fits them?\n  a) a /26   b) a /25   c) a /24", "b", "The idea, part 1: compare 90 with the sizes in the table."),
        ("q9", "Somebody breaks into the camera with the wrong address. Which devices can they reach directly, without passing the router?\n  a) the ones in piece B, the guests   b) the ones in piece C, the cameras   c) none at all", "a", "The idea, part 4: is there a door between two devices in the same piece?"),
    ],
    "2i_open_a_website/answers.txt": [
        ("q1", "Put these in the right order, first to last. Write the letters without spaces, like abcd.\n  a) the server sends back the page   b) your PC asks DNS for the address   c) the browser sends an HTTP request   d) your PC connects to the server on port 443", "bdca", "The idea: the diagram, from top to bottom."),
        ("q2", "Open trace.txt. How long did the DNS lookup take, in milliseconds? (just the number)", "24 | 24 ms", "The line that starts with DNS."),
        ("q3", "In trace.txt, which step took the longest?\n  a) DNS   b) connecting   c) the secure (TLS) handshake   d) waiting for the server's answer", "d", "Compare the numbers."),
        ("q4", "So the site feels slow. Where would you look first?\n  a) your Wi-Fi   b) the DNS server   c) the web server itself   d) your screen", "c", "The step that takes longest is where the time goes."),
        ("q5", "Which status code did the page get in the end?", "200", "The last request in trace.txt."),
        ("q6", "The first request in trace.txt went to http:// . What did the server answer?\n  a) the page   b) a redirect to https://   c) an error 404   d) nothing", "b", "301 and the Location."),
        ("q7", "Why do you often see NO DNS lookup the second time you open a site?\n  a) DNS is only used once a day   b) the PC remembers the answer for a while (a cache)   c) the site has moved   d) it's an error", "b", "The idea, part 2."),
    ],
    "2j_diagnosis/answers.txt": [
        ("t1", "ticket1.txt. What is the cause?\n  a) DNS   b) the PC got no address from DHCP   c) the website is down   d) the internet provider   e) the PC's clock", "b", "Step 1 of the checklist: look at the IPv4 address (2c)."),
        ("t2", "ticket2.txt. Same choices:\n  a) DNS   b) no address from DHCP   c) the website is down   d) the internet provider   e) the PC's clock", "a", "An address works, a name doesn't (2d)."),
        ("t3", "ticket3.txt. Same choices:\n  a) DNS   b) no address from DHCP   c) the website is down   d) the internet provider   e) the PC's clock", "c", "Everything works, except one port on one server (2e)."),
        ("t4", "ticket4.txt. Same choices:\n  a) DNS   b) no address from DHCP   c) the website is down   d) the internet provider   e) the PC's clock", "d", "How far does tracert get?"),
        ("t5", "ticket5.txt. Same choices:\n  a) DNS   b) no address from DHCP   c) the website is down   d) the internet provider   e) the PC's clock", "e", "Compare the certificate's dates with the date on the PC (2g)."),
        ("q6", "In ticket 1, what is a good first thing to try?\n  a) reinstall Windows   b) disconnect and connect again, so the PC asks for an address again   c) buy a new router   d) change the DNS server", "b", "Start with the smallest fix that fits the cause."),
        ("q7", "In ticket 3, a colleague wants to restart the office router. Good idea?\n  a) yes, it always helps   b) no: the network works, so it would only bother everyone", "b", "Fix where the problem is."),
        ("q8", "Why do you check your own PC before the internet?\n  a) it's closest and quickest to rule out   b) the internet never fails   c) it's more polite", "a", "The checklist goes from near to far."),
    ],
    "2k_assessment/quiz_a.txt": [
        ("q1", "Which one is a server?\n  a) a program that waits for requests and answers them   b) the fastest PC in the office   c) a browser   d) a network cable", "a", "2a: it's a role, not a size."),
        ("q2", "Which device passes data from your home network to the internet?\n  a) a switch   b) the router   c) the printer   d) the browser", "b", "2a: a router connects networks."),
        ("q3", "Private or public: 192.168.50.2", "private", "2b: everything that starts with 192.168 is private."),
        ("q4", "Private or public: 198.51.100.2", "public", "2b: it's in none of the three private ranges."),
        ("q5", "A program connects to 127.0.0.1. Which computer is that?\n  a) the router   b) the same computer   c) the DNS server   d) nobody's", "b", "2b: localhost."),
        ("q6", "10.1.2.3 and 10.1.9.3, both with mask 255.255.255.0. On the same network? (yes or no)", "no", "2c: with /24 the first three numbers have to match."),
        ("q7", "A laptop has the address 169.254.7.7. What happened?\n  a) it's on the internet directly   b) it asked for an address, and no DHCP server answered   c) it was hacked   d) nothing special", "b", "2c: 169.254 means: no answer from DHCP."),
        ("q8", "nslookup says \"Non-existent domain\". What do you check first?\n  a) the spelling of the name   b) the firewall   c) the cable   d) the certificate", "a", "2d: the DNS server answered: that name doesn't exist."),
        ("q9", "Who owns   microsoft.com.help-desk.example ?\n  a) Microsoft   b) the owner of help-desk.example", "b", "2d: read a name from the right."),
        ("q10", "Which port does plain HTTP normally use?", "80 | port 80", "2e: 80 for HTTP, 443 for HTTPS."),
        ("q11", "A file download has to arrive complete. TCP or UDP?", "tcp", "2e: TCP checks and sends again."),
        ("q12", "You ask for a page and get 404. What does that mean?\n  a) the server is down   b) the server is fine, but it has no such page   c) you're not allowed   d) DNS failed", "b", "2f: 4xx is about the request."),
        ("q13", "What is the host in   https://files.example.org/reports/may.pdf ?", "files.example.org", "2f: between :// and the next /."),
        ("q14", "What does the lock in your browser prove?\n  a) the company is honest   b) the connection is encrypted, to the name in the address bar   c) the site has no viruses   d) your password is strong", "b", "2g: a certificate is about the name, not about honesty."),
        ("q15", "Firewall rules: 1) block port 22 from anywhere  2) allow everything. Someone connects to port 22. Allow or block?", "block", "2h: the first match wins."),
        ("q16", "What does the browser need FIRST to open   https://www.example.com   for the first time?\n  a) the page   b) the certificate   c) the address, from DNS   d) a password", "c", "2i: without an address there's nothing to connect to."),
        ("q17", "Which command shows where you are in the folders? (terminal)", "pwd | get-location | gl", "1b: print working directory."),
        ("q18", "Why shouldn't you work as administrator all day?\n  a) it's slower   b) any bad program you open gets those rights too   c) Windows forbids it   d) it costs money", "b", "0e: use only the rights you need."),
    ],
    "2k_assessment/quiz_b.txt": [
        ("q1", "Your phone's weather app gets its forecast from the internet. What is the app?\n  a) the server   b) the client   c) the router   d) the network", "b", "2a: the one that asks is the client."),
        ("q2", "The internet connection is down. Which still works?\n  a) a website   b) a video call   c) copying a file to another PC at home   d) webmail", "c", "2a: the local network doesn't need the internet."),
        ("q3", "Private or public: 172.31.0.8", "private", "2b: 172.16 up to 172.31."),
        ("q4", "Private or public: 11.0.0.8", "public", "2b: only addresses that start with 10 are in that private range, not 11."),
        ("q5", "Ten people at home use the internet. How many public IPv4 addresses do they usually need?\n  a) ten   b) one, the router's   c) none", "b", "2b: they share the router's address."),
        ("q6", "10.1.2.3 and 10.1.9.3, both with mask 255.255.0.0. On the same network? (yes or no)", "yes", "2c: with /16 only the first two numbers have to match."),
        ("q7", "To which device does your PC send everything that's meant for another network?\n  a) the DNS server   b) the default gateway   c) the printer   d) localhost", "b", "2c: the gateway is the way out."),
        ("q8", "Pinging 203.0.113.80 works, but www.example.com can't be found. What is broken?\n  a) the cable   b) DNS   c) the web server   d) the firewall on the website", "b", "2d: the address works, only the name doesn't."),
        ("q9", "Which part of   mail.example.org   did somebody register?\n  a) mail   b) example.org   c) org   d) mail.example", "b", "2d: read a name from the right."),
        ("q10", "netstat says port 5000 is LISTENING. What does that mean?\n  a) a program is waiting for connections there   b) the port is blocked   c) you're being hacked   d) port 5000 is broken", "a", "2e: listening = waiting for clients."),
        ("q11", "Live sound in an online game. TCP or UDP?", "udp", "2e: speed matters more than getting every piece."),
        ("q12", "A site answers 503. Where is the problem?\n  a) in your request   b) at the server   c) in your browser   d) in your password", "b", "2f: 5xx is about the server."),
        ("q13", "What is the path in   https://files.example.org/reports/may.pdf ?", "/reports/may.pdf | reports/may.pdf", "2f: everything after the host name."),
        ("q14", "The certificate is for www.example.com, and the address bar says www.examp1e.com. What does the browser do?\n  a) nothing   b) it warns: the name doesn't match   c) it corrects the name", "b", "2g: the certificate has to be for exactly this name."),
        ("q15", "Firewall rules: 1) allow port 443 from anywhere  2) block everything. Someone connects to port 80. Allow or block?", "block", "2h: rule 1 doesn't match, rule 2 does."),
        ("q16", "What happens right AFTER the browser has the server's address?\n  a) it shows the page   b) it connects to that address, on port 443   c) it asks DNS again   d) it sends your password", "b", "2i: address, connection, secure handshake, request, answer."),
        ("q17", "Why can   .\\tool.exe   work, when   tool.exe   is \"not recognized\"?\n  a) the dot makes you administrator   b) PowerShell doesn't look in the current folder by itself   c) the file is broken", "b", "1f: only the PATH folders are searched, unless you write .\\ in front."),
        ("q18", "What does Windows look at to decide which program opens a file?\n  a) the extension   b) the size   c) the date   d) the icon", "a", "0b: the part after the last dot."),
    ],
    "2k_assessment/case_a.txt": [
        ("c1", "Read output-a.txt. What is this PC's own IPv4 address?", "10.20.5.31", "2b: the line IPv4 Address."),
        ("c2", "Does the PC reach its router? (yes or no)", "yes", "2j: the ping to the Default Gateway."),
        ("c3", "Does DNS work? (yes or no)", "yes", "2d: nslookup gives an address for the name."),
        ("c4", "Which port on intranet.example.com doesn't answer?", "443 | port 443", "2e: TcpTestSucceeded : False."),
        ("c5", "What is the cause?\n  a) DNS   b) no address from DHCP   c) the web service on intranet.example.com isn't running, or is blocked   d) the router is down   e) the PC's clock", "c", "2j: go down the checklist. Which is the first step that fails?"),
        ("c6", "Whom do you tell?\n  a) the internet provider   b) whoever runs the intranet server   c) everyone: turn off your PCs   d) nobody", "b", "2j: the problem is where the first failing step is."),
    ],
    "2k_assessment/case_b.txt": [
        ("c1", "Read output-b.txt. What is the address of the DNS server that this PC uses?", "10.20.9.53", "2b: the line DNS Servers."),
        ("c2", "Does the PC reach its router? (yes or no)", "yes", "2j: the ping to the Default Gateway."),
        ("c3", "Does the PC reach an address on the internet? (yes or no)", "yes", "2j: the ping to 203.0.113.80."),
        ("c4", "What does nslookup say? (two words)\n  Write the words that say nobody answered.", "timed out | timed-out | request timed out | request timed-out | dns request timed out", "2d: read the lines that start with ***, or DNS request."),
        ("c5", "What is the cause?\n  a) DNS   b) no address from DHCP   c) the website is down   d) the internet provider   e) the PC's clock", "a", "2j: an address works, a name doesn't."),
        ("c6", "Other PCs use the DNS server 10.20.5.53, and they work fine. What is the smallest fix?\n  a) a new PC   b) set this PC's DNS server right (or let DHCP do it)   c) restart the internet   d) turn off the firewall", "b", "2c and 2d: the PC asks the wrong server."),
    ],
}

MADE_UP = "(Practice output, made up for this course. Your own computer shows other values.)\n\n"


def adapter(ip: str, mask: str, gateway: str, dns: str, dhcp: str = "") -> str:
    lines = [("DHCP Enabled", "Yes"), ("IPv4 Address", ip), ("Subnet Mask", mask), ("Default Gateway", gateway), ("DHCP Server", dhcp), ("DNS Servers", dns)]
    return ("PS C:\\Users\\sam> ipconfig /all\n\nWireless LAN adapter Wi-Fi:\n\n"
            + "".join(f"   {name}{(' .' * 20)[len(name) % 2:][:35 - len(name)]} : {value}".rstrip() + "\n" for name, value in lines))


def ping(target: str, ok: bool, ms: int = 2) -> str:
    reply = f"Reply from {target}: bytes=32 time={ms}ms TTL=64\n" if ok else "Request timed out.\n"
    got = 4 if ok else 0
    return (f"\nPS C:\\Users\\sam> ping {target}\n\nPinging {target} with 32 bytes of data:\n" + reply * 4
            + f"\nPing statistics for {target}:\n    Packets: Sent = 4, Received = {got}, Lost = {4 - got} ({0 if ok else 100}% loss)\n")


def lookup(name: str, server: str, address: str) -> str:
    return (f"\nPS C:\\Users\\sam> nslookup {name}\nServer:  dns.home.example\nAddress:  {server}\n\n"
            f"Non-authoritative answer:\nName:    {name}\nAddress:  {address}\n")


def no_dns(name: str, server: str) -> str:
    return (f"\nPS C:\\Users\\sam> nslookup {name}\nDNS request timed out.\n    timeout was 2 seconds.\nServer:  UnKnown\nAddress:  {server}\n\n"
            "DNS request timed out.\n    timeout was 2 seconds.\n*** Request to UnKnown timed-out\n")


def port(name: str, address: str, number: int, ok: bool) -> str:
    return (f"\nPS C:\\Users\\sam> Test-NetConnection {name} -Port {number}\n\nComputerName     : {name}\nRemoteAddress    : {address}\n"
            f"RemotePort       : {number}\nInterfaceAlias   : Wi-Fi\nTcpTestSucceeded : {ok}\n")


HOME = adapter("192.168.1.23", "255.255.255.0", "192.168.1.1", "192.168.1.1", "192.168.1.1")
WEB = "203.0.113.80"

SHARED = {
    "2l_wifi/router.txt": MADE_UP.replace("output", "settings") + """Linden Dental: the settings page of the router

s1  internet connection     connected, public address 203.0.113.61
s2  Wi-Fi name              LindenDental
s3  Wi-Fi security          WPA2/WPA3
s4  Wi-Fi password          (hidden: 24 characters)
s5  guest network           off
s6  admin account           name admin, password admin (never changed)
s7  router software         1.0.4 (2.3.1 is available, since 14 months)
s8  settings page           opens only from the inside, not from the internet
""",
    "2l_wifi/networks.txt": MADE_UP.replace("output", "data") + """The sign on the counter of Cafe Harvest:

    Our Wi-Fi: CafeHarvest     Password: ask us at the counter

What your phone sees, the strongest signal first:

    name                security     signal
n1  CafeHarvest         open         ||||
n2  CafeHarvest_Free    open         ||||
n3  Harvest-Staff       WPA3         |||
n4  CafeHarvest         WPA2/WPA3    |||
n5  BusStop-WiFi        open         |
""",
    "2m_subnets/hotel.txt": MADE_UP.replace("output", "data") + f"""Hotel Seaview had one network, {HOTEL}, and cut it into four pieces.
Between the pieces is the router, with firewall rules.

piece  network          used for
-----  ---------------  -----------
""" + "".join(f"{p}      {str(net):<15}  {HOTEL_USE[p]}\n" for p, net in PIECES.items()) + """
device      address
----------  -----------
""" + "".join(f"{d:<10}  {a}\n" for d, a in HOTEL_DEVICES.items()),
    "2b_ip_addresses/ipconfig.txt": MADE_UP + HOME,
    "2c_same_network/devices.txt": MADE_UP.replace("output", "data") + """Every device in this house uses the mask 255.255.255.0.

name       address
---------  ---------------
router     192.168.1.1
laptop     192.168.1.23
phone      192.168.1.40
tablet     169.254.18.3
printer    192.168.1.60
camera     192.168.7.12
""",
    "2d_dns/lookup-ok.txt": MADE_UP + lookup("www.example.com", "192.168.1.1", WEB).lstrip("\n"),
    "2d_dns/lookup-fails.txt": MADE_UP + "First lookup\n------------\n" + """PS C:\\Users\\sam> nslookup www.exmaple.example
Server:  dns.home.example
Address:  192.168.1.1

*** dns.home.example can't find www.exmaple.example: Non-existent domain

Second lookup
-------------
""" + no_dns("www.example.com", "192.168.1.99").lstrip("\n"),
    "2e_ports/netstat.txt": MADE_UP + """PS C:\\Users\\sam> netstat -ano

Active Connections

  Proto  Local Address          Foreign Address        State           PID
  TCP    0.0.0.0:135            0.0.0.0:0              LISTENING       976
  TCP    0.0.0.0:445            0.0.0.0:0              LISTENING       4
  TCP    0.0.0.0:3389           0.0.0.0:0              LISTENING       1184
  TCP    127.0.0.1:5432         0.0.0.0:0              LISTENING       6120
  TCP    192.168.1.23:50112     203.0.113.80:443       ESTABLISHED     8842
  TCP    192.168.1.23:50118     198.51.100.25:993      ESTABLISHED     7310
  UDP    0.0.0.0:5353           *:*                                    2044
""",
    "2g_https/certificate.txt": MADE_UP + """Certificate

Issued to:    www.example.com
Issued by:    Example Trust CA
Valid from:   2026-08-20
Valid to:     2026-11-18
Also valid for these names:  example.com, www.example.com
""",
    "2h_firewalls/rules.txt": MADE_UP.replace("output", "rules") + """The firewall in front of a small office. It reads the rules from top to bottom, and the FIRST one that matches decides.

rule  from              to port   what to do
----  ----------------  --------  ----------
1     anywhere          443       allow
2     192.168.1.0/24    3389      allow
3     anywhere          3389      block
4     anywhere          any       block
""",
    "2i_open_a_website/trace.txt": MADE_UP + """What the browser did after typing   example.com   (a simplified log)

request 1:  http://example.com/
  DNS        example.com is 203.0.113.80                 24 ms
  connect    203.0.113.80 port 80                        11 ms
  sent       GET /
  answer     301 Moved Permanently
             Location: https://example.com/

request 2:  https://example.com/
  DNS        (already known)                              0 ms
  connect    203.0.113.80 port 443                       12 ms
  secure     TLS handshake, certificate for example.com  31 ms
  sent       GET /
  wait       waiting for the server's answer           1840 ms
  answer     200 OK, 14 kB of HTML
""",
    "2j_diagnosis/ticket1.txt": MADE_UP + '"Since this morning nothing works. No websites, no printer."\n\n' + adapter("169.254.77.12", "255.255.0.0", "", "")
        + ping("192.168.1.1", False),
    "2j_diagnosis/ticket2.txt": MADE_UP + '"The internet is broken! Every website says: server not found."\n\n'
        + adapter("192.168.1.23", "255.255.255.0", "192.168.1.1", "192.168.1.99", "192.168.1.1")
        + ping("192.168.1.1", True) + ping(WEB, True, 18) + no_dns("www.example.com", "192.168.1.99"),
    "2j_diagnosis/ticket3.txt": MADE_UP + '"I can\'t open shop.example.org. Everything else is fine."\n\n' + HOME + ping("192.168.1.1", True)
        + lookup("shop.example.org", "192.168.1.1", "198.51.100.25") + port("www.example.com", WEB, 443, True) + port("shop.example.org", "198.51.100.25", 443, False),
    "2j_diagnosis/ticket4.txt": MADE_UP + '"No internet in the whole office. The Wi-Fi symbol looks normal."\n\n' + HOME + ping("192.168.1.1", True) + ping(WEB, False) + f"""
PS C:\\Users\\sam> tracert -d {WEB}

Tracing route to {WEB} over a maximum of 30 hops

  1     2 ms     1 ms     2 ms  192.168.1.1
  2     *        *        *     Request timed out.
  3     *        *        *     Request timed out.
  4     *        *        *     Request timed out.
""",
    "2j_diagnosis/ticket5.txt": MADE_UP + '"Every https site says: your connection is not private. On my phone, on the same Wi-Fi, they all work."\n\n' + HOME
        + lookup("www.example.com", "192.168.1.1", WEB) + port("www.example.com", WEB, 443, True) + """
What the browser shows about the certificate:
   Issued to:    www.example.com
   Valid from:   2026-10-02
   Valid to:     2026-12-31

PS C:\\Users\\sam> Get-Date

Tuesday, January 1, 2019 00:14:09
""",
    "2k_assessment/output-a.txt": MADE_UP + '"The intranet page doesn\'t open. Other websites do."\n\n'
        + adapter("10.20.5.31", "255.255.255.0", "10.20.5.1", "10.20.5.53", "10.20.5.1") + ping("10.20.5.1", True)
        + lookup("intranet.example.com", "10.20.5.53", "10.20.8.10") + ping("10.20.8.10", True, 3) + port("intranet.example.com", "10.20.8.10", 443, False)
        + port("www.example.com", WEB, 443, True),
    "2k_assessment/output-b.txt": MADE_UP + '"I moved to another desk, and now no website opens."\n\n'
        + adapter("10.20.5.44", "255.255.255.0", "10.20.5.1", "10.20.9.53", "10.20.5.1") + ping("10.20.5.1", True) + ping(WEB, True, 19)
        + no_dns("www.example.com", "10.20.9.53"),
}


def main() -> None:
    for rel, questions in FILES.items():
        for root, is_reference in ((COURSE, False), (SOL, True)):
            write(root, f"{C}/{rel}", answers_file(rel.split("_")[0], questions, reference=is_reference))
    for rel, text in SHARED.items():
        for root in (COURSE, SOL):
            write(root, f"{C}/{rel}", text)
    print(f"wrote {len(FILES)} question files and {len(SHARED)} practice files into {COURSE} and {SOL}")


if __name__ == "__main__":
    main()
