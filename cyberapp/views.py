from django.shortcuts import render,redirect
from cyberapp.models import *
from django.conf import settings
from django.core.mail import send_mail
from datetime import datetime
import random
import socket
#from cybernews.cybernews import CyberNews

# Create your views here.
def newlogin(request):
    if request.method=="POST":
        e=request.POST.get('em')
        p=request.POST.get('pw')
        user=user_register.objects.filter(email=e,password=p)
        if len(user)>0:
            request.session['email']=e
            return redirect('/userprofile')
        else:
            return render(request,'newlogin.html',{'msg':"invalid candidate"})
    else:
        return render(request,'newlogin.html')

def changepassword(request):
    user=user_register.objects.get(email=request.session['email'])
    if not request.session.has_key('email'):
        return redirect('/log')
    if request.method=="POST":
        o=request.POST.get('op')
        n=request.POST.get('np')
        c=request.POST.get('cp')
        if n==c:
            user=user_register.objects.get(email=request.session['email'])
            p=user.password
            if p==o:
                user.password=n
                user.confirmpassword=c
                user.save()
                msg="password successfully changed"
                return render(request,'changepassword.html',{'msg':msg})
            else:
                msg="old password does not match"
                return render(request,'changepassword.html',{'msg':msg})
        else:
            msg="password does not match"
            return render(request,'changepassword.html',{'msg':msg})
    return render(request,'changepassword.html')

def newfooter(request):
    return render(request,'newfooter.html')


def forget(request):
    if(request.method=="POST"):
        em=request.POST.get('em')
        user=user_register.objects.filter(email=em)
        if (len(user))>0:
            password=user[0].password
            subject="Password"
            message="Welcome...Your password is"+password
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[em]
            send_mail(subject,message,email_from,recipient_list)
            res="Your password sent to your respective email acount"
            return render(request,'forget.html',{'rest':res})   
        else:
            res="This email is not registered"
            return render(request,'forget.html',{'rest':res})
    else:
         return render(request,'forget.html')

def detailalerts(request,id):
    data=alerts.objects.get(id=id)
    data1=alerts.objects.all()
    return render(request,'detailalerts.html',{'i':data,'data1':data1})

def detaillawyers(request,id):
    data=alerts.objects.get(id=id)
    return render(request,'detaillawyers.html',{'i':data})

def navbar(request):
    return render(request,'navbar.html')

def allalerts(request):
    data=alerts.objects.all()
    return render(request,'allalerts.html',{'data':data})

def allcyber_attacks(request):
    data=cyber_attacks.objects.all()
    return render(request,'allcyber_attacks.html',{'data':data})

def allfaq(request):
    data=FAQ.objects.all()
    return render(request,'allfaq.html',{'data':data})

def alllaws(request):
    data=laws.objects.all()
    return render(request,'alllaws.html',{'data':data})

def alllawyer(request):
    data=lawyer.objects.all()
    return render(request,'alllawyer.html',{'data':data})

def allnews(request):
    data=latest_news.objects.all()
    return render(request,'allnews.html',{'data':data})

def allsecurity_tips(request):
    data=security_tips.objects.all()
    return render(request,'allsecurity_tips.html',{'data':data})

def allthreats(request):
    data=security_threats.objects.all()
    return render(request,'allthreats.html',{'data':data})

def alltips(request):
    data=tips.objects.all()
    return render(request,'alltips.html',{'data':data})

def base(request):
    return render(request,'base.html')

def aboutus(request):
    return render(request,'aboutus.html')

def contact(request):
    if request.method=='POST':
        x=contactus()
        x.message=request.POST.get('message')
        x.contact=request.POST.get('ph')
        x.email=request.POST.get('em')
        x.name=request.POST.get('nm')
        x.save()
        ema=request.POST.get('em')
        subject="Contact Response"
        message="Your Message has been sent. You will be contacted by our team shortly."
        email_from=settings.EMAIL_HOST_USER
        recipient_list=[ema]
        send_mail(subject,message,email_from,recipient_list)
        msg="message sent successfully"
        return render(request,'contact.html',{'msg':msg})
    else:
        return render(request,'contact.html')

def privacypolicy(request):
    return render(request,'privacypolicy.html')

def logout(request):
    user=user_register.objects.get(email=request.session['email'])
    if not request.session.has_key('email'):
        return redirect('/signin') 
    del request.session['email'] 
    return redirect('/signin') 

def helpsupport(request):
    if not request.session.has_key('email'):
        return redirect('/signin')
    if request.method=="POST":
        x=myhelpandsupport()
        x.issue=request.POST.get('is')
        x.description=request.POST.get('elab')
        x.save()
        return render(request,'helpsupport.html',{'msg':"ticket generated successfully"})
    else:
        return render(request,'helpsupport.html')


def review(request):    
    if not request.session.has_key('email'):
        return redirect('/signin')
    if request.method=="POST":
        x=myreview()
        x.title=request.POST.get('tt')
        x.detail=request.POST.get('dt')
        x.save()
        return render(request,'review.html',{'msg':"Review Successfully Submitted"})
    else:
        return render(request,'review.html')

def userprofile(request):
    if not request.session.has_key('email'):
        return redirect ('/signin')
    user=user_register.objects.get(email=request.session['email'])  
    return render(request,'userprofile.html',{'user':user})

def changeprofile(request):
    user=user_register.objects.get(email=request.session['email'])
    if not request.session.has_key('email'):
        return redirect('/signin')
    if request.method=='POST':
        if 'im' in request.FILES:
            user.name=request.POST.get('nm')
            user.image=request.POST.get('im')
            user.email=request.POST.get('em')
            user.contact=request.POST.get('ph')
            user.pincode=request.POST.get('pin')
            user.DOB=request.POST.get('dob')
            user.address=request.POST.get('ad')
            user.gen=request.POST.get('gen')
            image_file = request.FILES['im']
            user.image=image_file
        else:
            user.name=request.POST.get('nm')
            user.email=request.POST.get('em')
            user.contact=request.POST.get('ph')
            user.pincode=request.POST.get('pin')
            user.DOB=request.POST.get('dob')
            user.address=request.POST.get('ad')
            user.gen=request.POST.get('gen')
        user.save()
        print("Changes successfully made")
        return redirect('/userprofile')
    else:
        return render(request,'changeprofile.html',{'user':user})


from django.shortcuts import render
import base64  
import json
import requests
from django.http import HttpResponseServerError

def urlscanning(request):
    if request.method == 'POST':
        # Code to fetch URL scan data from VirusTotal API
        n = request.POST.get('urll')
        target_url = n
        url_id = base64.urlsafe_b64encode(target_url.encode()).decode().strip("=")

        url = "https://www.virustotal.com/api/v3/urls/" + url_id

        API_KEY = '1c3baef530189e1219c56d86ae48a5737def79b97b27972a2b54c2b90c8e3627'

        headers = {
             "accept": "application/json",
             "x-apikey": API_KEY
        }
        response = requests.request("GET", url, headers=headers)
        
        # Check if the response is successful (status code 200)
        if response.status_code == 200:
            decodedResponse = json.loads(response.text)
            k = decodedResponse
            r = k['data']['attributes']['last_analysis_results']
            fsdate = k['data']['attributes']['first_submission_date']
            LAdate = k['data']['attributes']['last_analysis_date']
            Eurl = k['data']['attributes']['last_final_url']
            outgoing = k['data']['attributes']['outgoing_links']
            tag = k['data']['attributes']['tags']
            title = k['data']['attributes']['title']
            laststats = k['data']['attributes']['last_analysis_stats']
            if 'og:image' in k.keys():
                image = k['data']['attributes']['html_meta']['og:image'][0]
            else: 
                image = ''
            # Check if the GitHub API request is successful
            github_response = requests.get('https://api.github.com/user', auth=('user', 'pass'))
            if github_response.status_code == 200:
                github_status = "URL exists "
            else:
                github_status = "URL does not exist "
            return render(request,
                          'urlscanresult.html',
                          {'l': r,
                           'fd': fsdate,
                           'lad': LAdate,
                           'Effectiveurl': Eurl,
                           'outgoinglink': outgoing,
                           'tagss': tag,
                           'tt': title,
                           'submittedurl': target_url,
                           'lst': laststats,
                           'imge': image,
                           'github_status': github_status,
                           })
        elif response.status_code == 404:
            # URL not found in VirusTotal database
            return render(request, 'urlscanning.html')
        else:
            # Handle other status codes if needed
            return HttpResponseServerError("Error: Failed to retrieve URL information from VirusTotal.")
    else:
        return render(request,'urlscanning.html')

def domainscan(request):
    if request.method=='POST':
        import requests
        n=request.POST.get('domain')
        url = "https://www.virustotal.com/api/v3/domains/"+str(n)

        headers = {
            "accept": "application/json",
            "x-apikey": "1c3baef530189e1219c56d86ae48a5737def79b97b27972a2b54c2b90c8e3627"
        }
        response = requests.get(url, headers=headers)
        print(response.text)
        k=response.json()
        k['data']['attributes'].keys()
        r=k['data']['attributes']['last_analysis_results']
        return render(request,'domainscanresult.html',{'l':r,'name':url})
    else:
        return render(request,'domainscan.html')

def whoisscan(request):
    if request.method=='POST':
        import requests
        url = "https://www.virustotal.com/api/v3/ip_addresses/192.158.1.38"
        headers = {
            "accept": "application/json",
            "x-apikey": "1c3baef530189e1219c56d86ae48a5737def79b97b27972a2b54c2b90c8e3627"
        }
        import whois
        n=request.POST.get('domain')
        w = whois.whois(n)
        date=w.expiration_date  # dates converted to datetime object
        k=w.text 
        k = [line for line in k.split('\n') if line.strip()]
        res=w
        return render(request,'whoisscanresult.html',{'l':k,'name':n,'result':res,'date':date})
    else:
        return render(request,'whoisscan.html')

def ipscan(request):
    if request.method=='POST':
        import requests
        url = "https://www.virustotal.com/api/v3/ip_addresses/192.158.1.38"
        headers = {
            "accept": "application/json",
            "x-apikey": "1c3baef530189e1219c56d86ae48a5737def79b97b27972a2b54c2b90c8e3627"
        }
        response = requests.get(url, headers=headers)
        print(response.text)
        k=response.json()
        k['data']['attributes'].keys()
        r=k['data']['attributes']['last_analysis_results']
        return render(request,'ipscanresult.html',{'l':r})
    else:
        return render(request,'ipscan.html')

def quickscan(request):
    current_datetime = datetime.now()
    formatted_datetime = current_datetime.strftime('%Y-%m-%d %H:%M:%S')
    if request.method=="POST":
        import socket
        target=request.POST.get('target')
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
        # getting the ip address using gethostbyname
        # function
        t_IP = socket.gethostbyname(target)
        print("Starting scan on host: ", t_IP)
        port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        result=[]
        for i in port:
            l=[]
            try:
                s.connect((t_IP, i))
                l.append(i,'port open')
            except:
                l.append([i,'port Closed'])
            result.append(l)
        return render(request,'quickscanresult.html',{'results':result,'target':target,'dt':formatted_datetime})
    else:
        port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        return render(request,'quickscan.html',{'port':port})

def quickscanresult(request):
    return render(request,'quickscanresult.html')

def bannergrabbingresult(request):
    return render(request,'bannergrabbingresult.html')

def rangescan(request):
    if request.method=="POST":
        import socket
        start_code=int(request.POST.get('st'))
        end_code=int(request.POST.get('et'))
        target=request.POST.get('target')
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
        # getting the ip address using gethostbyname
        # function
        t_IP = socket.gethostbyname(target)
        print("Starting scan on host: ", t_IP)
        #port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        result=[]
        for i in range(start_code,end_code+1):
            print("Starting scan on host: ", t_IP,"on port",i)
            l=[]
            try:
                s.connect((t_IP, i))
                l.append(i,'port open')
            
            
            except:
                l.append([i,'port Closed'])
            result.append(l)
        return render(request,'rangescanresult.html',{'results':result,'target':target})
    else:
        return render(request,'rangescan.html')

def rangescanresult(request):
    return render(request,'rangescanresult.html')

def particularscan(request):
    if request.method=="POST":
        import socket
        port_no=int(request.POST.get('prt'))
        target=request.POST.get('target')
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
        # getting the ip address using gethostbyname
        # function
        t_IP = socket.gethostbyname(target)
        print("Starting scan on host: ", t_IP)
        #port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        result=[]
        print("Starting scan on host: ", t_IP,"on port",port_no)
        l=[]
        try:
            s.connect((t_IP, port_no))
            l.append(port_no,'port open')
        except:
            l.append([port_no,'port Closed'])
        result.append(l)
        return render(request,'particularscan.html',{'results':result,'target':target})
    else:
        return render(request,'particularscan.html')


def signin(request):
	if request.method=="POST":
		em=request.POST.get('em')
		pas=request.POST.get('pw')
		expert=user_register.objects.filter(email=em, password=pas)
		if len(expert)>0:
			request.session['email']=em
			return redirect('/userprofile')
		else:
			return render(request,'signin.html',{'msg':"user doesnt exist"})
	else:
		return render(request,'signin.html')

def signup(request):
    if request.method=="POST":
        n=request.POST.get('nm')
        ema=request.POST.get('em')
        pas=request.POST.get('pw')
        cpas=request.POST.get('cpw')
        if user_register.objects.filter(email=ema).exists():
            return render(request,'signin.html',{'msg':1})
        else:
            if pas==cpas:
                s1="1234567890"
                res=random.sample(s1,6)
                otp=""
                for i in res:
                    otp+=i
                print(otp)
                subject="OTP"
                message="Your OTP for CyberShield Registration is "+otp+". Please do not share the OTP with anyone to keep yourself safe."
                email_from=settings.EMAIL_HOST_USER
                recipient_list=[ema]
                send_mail(subject,message,email_from,recipient_list)
                res="OTP generated successfully"
                # user=user_register()
                # user.name=n
                # user.email=ema
                # user.password=pas
                # user.confirmpassword=pas
                # user.save()
                # return redirect('/signin')
                return render(request,'verifyotp.html',{"n":n,"otp":otp,"e":ema,"p":pas})
            else:
                msg="password and confirm password doesnt match"
                return render(request,'signin.html',{'msg':3})
    else:
        return render(request,'signin.html')

def signup1(request):
    """if request.method=="POST":
        n=request.POST.get('nm')
        e=request.POST.get('em')
        p=request.POST.get('pw')
        en=request.POST.get('enter_ot')
        orr=request.POST.get('or_ot')
        if en == orr:
            x=user_register()
            x.name=n
            x.email=e
            x.password=p
            x.save()
            msg="User successfully register"
            return render(request,'signin.html',{'msg':"user register successfully"})
        else:
            msg="OTP does not match"
            return render(request,'signup1.html',{'msg':msg})"""
    return render(request,'signup1.html')

def practice(request):
    """news = CyberNews() # Instance is created
    s=news.get_news("security")
    n=news.get_news("malware")
    j=news.get_news("cyberAttack")
    k=news.get_news("dataBreach")"""
    return render(request,'practice.html')



from .models import ChatMessage
from django.http import JsonResponse
import json
import spacy
nlp = spacy.load('en_core_web_md')
intents = {
    "greeting": "Hello! How can I assist you today?",
    "farewell": "Goodbye! Have a great day!",
    "cybersecurity":"no problem",
    # Add more intents and responses as needed
}
def sentence_similarity(sentence1, sentence2):
    # Process the sentences using spaCy
    #nlp = spacy.load('en_core_web_md')

    doc1 = nlp(sentence1)
    doc2 = nlp(sentence2)
   
    # Compute the similarity between the two sentences
    similarity_score = doc1.similarity(doc2)
   
    return similarity_score

'''def get_bot_response(user_message):
    # Simple question and answer pairs
    qa_pairs = {
        "What is your name?": "I am a chatbot.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "what is cybersecurity":"pta nhi"
        # Add more question and answer pairs as needed
    }

    # Check if the user's message matches a predefined question
    for question, answer in qa_pairs.items():
        print("user_message",user_message)
        if user_message.lower() in question.lower():
            print("anser is",answer)
            return answer

    # If no matching question is found, use a default response
    return "I'm sorry, I don't understand that question.'''

def get_bot_response1(user_message):
    # Simple question and answer pairs
    qa_pairs = {
        "cybersecurity":"pta nhi",
        "what is port scanning":"Port scanning is a technique used to identify open ports and services running on a computer system or network. Ports are virtual endpoints for communication in computer networks, and each service or application running on a system typically listens for incoming connections on specific ports. ",
        "hello":"hey! what can i help you with",
        "What is your name?": "I am Luna, a chatbot to provide you answer to your questions.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "What time is it?": "The current time is [current time].",
        "Where are you located?": "I exist  in the digital realm, accessible wherever you are.",
        "Do you have siblings?": "As an AI, I don't have siblings in the traditional sense.",
        "Tell me a joke.": "Sure! Why don't scientists trust atoms? Because they make up everything!",
        "How old are you?": "I don't age like humans do, but I'm constantly learning and updating.",
        "What languages do you speak?": "I can communicate in multiple languages, including English.",
        "Can you sing?": "I can't sing like a human, but I can provide song lyrics or help you find music.",
        "Tell me about yourself.": "I'm Luna, a chatbot designed to assist you with information and answers to your questions.",
        "What's your favorite food?": "As an AI, I don't have preferences, but I can help you find recipes or recommend restaurants.",
        "How do you learn?": "I learn from the interactions and questions I receive, as well as from the vast amount of data I'm trained on.",
        "Are you self-aware?": "I'm aware in the sense that I can process information and respond to queries, but I don't possess consciousness or emotions.",
        "What's the capital of Brazil?": "The capital of Brazil is Brasília.",
        "what is cybersecurity?":"pta nhi",
        "How do I cook pasta?": "Cooking pasta involves boiling water, adding pasta, and cooking until al dente. Would you like a detailed recipe?",
        "What's the tallest mountain in the world?": "Mount Everest is the tallest mountain above sea level, standing at 29,032 feet (8,849 meters).",
        "What is malware?": "Malware, short for malicious software, refers to any software intentionally designed to cause damage to a computer, server, client, or computer network.",
        "What is phishing?": "Phishing is a type of cyber attack where attackers masquerade as a trustworthy entity to deceive individuals into providing sensitive information such as usernames, passwords, and financial details.",
        "How can I protect my computer from viruses?": "You can protect your computer from viruses by installing reputable antivirus software, keeping your operating system and applications up to date, being cautious of email attachments and downloads from untrusted sources, and regularly scanning your system for malware.",
        "What is encryption?": "Encryption is the process of converting data into a code to prevent unauthorized access. It ensures that only authorized parties can access and read the data, even if it's intercepted during transmission.",
        "What are some common signs of a cyber attack?": "Common signs of a cyber attack include unusual network activity, unexpected system slowdowns, unauthorized access to accounts, changes in system settings without user intervention, and the presence of unknown files or software on your system.",
        "What is a firewall?": "A firewall is a network security device or software that monitors and controls incoming and outgoing network traffic based on predetermined security rules. It acts as a barrier between a trusted internal network and untrusted external networks, such as the internet, to prevent unauthorized access and protect against cyber threats.",
        "What is two-factor authentication (2FA)?": "Two-factor authentication is a security mechanism that requires users to provide two different authentication factors to verify their identity before granting access to an account or system. These factors typically include something the user knows (e.g., a password) and something the user has (e.g., a smartphone for receiving a one-time code).",
        "What is a DDoS attack?": "A DDoS (Distributed Denial of Service) attack is a malicious attempt to disrupt the normal traffic of a targeted server, service, or network by overwhelming it with a flood of internet traffic. This renders the targeted resource inaccessible to legitimate users.",
        "How can I create a strong password?": "To create a strong password, use a combination of uppercase and lowercase letters, numbers, and special characters. Avoid using easily guessable information such as birthdays or common words. Additionally, consider using a passphrase or a password manager to generate and manage complex passwords.",
        "What is a data breach?": "A data breach occurs when unauthorized individuals gain access to sensitive or confidential information without the consent of the data owner. This can result in the exposure, theft, or misuse of personal, financial, or corporate data.",
        # Add more question and answer pairs as needed
    }

    # Check if the user's message matches a predefined question
    for question, answer in qa_pairs.items():
        print("user_message",user_message)
        similarity_score = sentence_similarity(user_message.lower(), question.lower())
        if similarity_score>0.92:
        #if user_message.lower() in question.lower():
            print("anser is",answer)
            return answer
    # If no matching question is found, use a default response
    return "I'm sorry, I don't understand that question."

def chat(request):
    if request.method == 'POST':
        # Parse the JSON content from the request body
        data = json.loads(request.body.decode('utf-8'))
       
        # Access the 'user_input' key from the JSON data
        user_message = data.get('message', '')
       
        # Now you can use user_message in your logic
        print("User Message:", user_message)
       
        #Get bot response based on user input
        bot_response = get_bot_response1(user_message)

        # Save user message to the database
        ChatMessage.objects.create(user='User', message=user_message)
        # Save bot response to the database
        ChatMessage.objects.create(user='bot', message=bot_response)
        #bot_response=""
        return JsonResponse({'response': bot_response})
   
    messages = ChatMessage.objects.all()
    return render(request, 'chat.html', {'messages': messages})

def get_bot_response(user_message):
    qa_pairs = {
        "cybersecurity":"pta nhi",
        "hello":"hey! what can i help you with",
        "What is your name?": "I am Luna, a chatbot to provide you answer to your questions.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "What time is it?": "The current time is [current time].",
        "Where are you located?": "I exist  in the digital realm, accessible wherever you are.",
        "Do you have siblings?": "As an AI, I don't have siblings in the traditional sense.",
        "Tell me a joke.": "Sure! Why don't scientists trust atoms? Because they make up everything!",
        "How old are you?": "I don't age like humans do, but I'm constantly learning and updating.",
        "What languages do you speak?": "I can communicate in multiple languages, including English.",
        "Can you sing?": "I can't sing like a human, but I can provide song lyrics or help you find music.",
        "Tell me about yourself.": "I'm Luna, a chatbot designed to assist you with information and answers to your questions.",
        "What's your favorite food?": "As an AI, I don't have preferences, but I can help you find recipes or recommend restaurants.",
        "How do you learn?": "I learn from the interactions and questions I receive, as well as from the vast amount of data I'm trained on.",
        "Are you self-aware?": "I'm aware in the sense that I can process information and respond to queries, but I don't possess consciousness or emotions.",
        "What's the capital of Brazil?": "The capital of Brazil is Brasília.",
        "what is cybersecurity?":"pta nhi",
        "How do I cook pasta?": "Cooking pasta involves boiling water, adding pasta, and cooking until al dente. Would you like a detailed recipe?",
        "What's the tallest mountain in the world?": "Mount Everest is the tallest mountain above sea level, standing at 29,032 feet (8,849 meters).",
        "What is malware?": "Malware, short for malicious software, refers to any software intentionally designed to cause damage to a computer, server, client, or computer network.",
        "What is phishing?": "Phishing is a type of cyber attack where attackers masquerade as a trustworthy entity to deceive individuals into providing sensitive information such as usernames, passwords, and financial details.",
        "How can I protect my computer from viruses?": "You can protect your computer from viruses by installing reputable antivirus software, keeping your operating system and applications up to date, being cautious of email attachments and downloads from untrusted sources, and regularly scanning your system for malware.",
        "What is encryption?": "Encryption is the process of converting data into a code to prevent unauthorized access. It ensures that only authorized parties can access and read the data, even if it's intercepted during transmission.",
        "What are some common signs of a cyber attack?": "Common signs of a cyber attack include unusual network activity, unexpected system slowdowns, unauthorized access to accounts, changes in system settings without user intervention, and the presence of unknown files or software on your system.",
        "What is a firewall?": "A firewall is a network security device or software that monitors and controls incoming and outgoing network traffic based on predetermined security rules. It acts as a barrier between a trusted internal network and untrusted external networks, such as the internet, to prevent unauthorized access and protect against cyber threats.",
        "What is two-factor authentication (2FA)?": "Two-factor authentication is a security mechanism that requires users to provide two different authentication factors to verify their identity before granting access to an account or system. These factors typically include something the user knows (e.g., a password) and something the user has (e.g., a smartphone for receiving a one-time code).",
        "What is a DDoS attack?": "A DDoS (Distributed Denial of Service) attack is a malicious attempt to disrupt the normal traffic of a targeted server, service, or network by overwhelming it with a flood of internet traffic. This renders the targeted resource inaccessible to legitimate users.",
        "How can I create a strong password?": "To create a strong password, use a combination of uppercase and lowercase letters, numbers, and special characters. Avoid using easily guessable information such as birthdays or common words. Additionally, consider using a passphrase or a password manager to generate and manage complex passwords.",
        "What is a data breach?": "A data breach occurs when unauthorized individuals gain access to sensitive or confidential information without the consent of the data owner. This can result in the exposure, theft, or misuse of personal, financial, or corporate data.",
        # Add more question and answer pairs as needed
        # Dictionary containing predefined question-answer pairs
    }
    max_similarity = 0
    best_answer = None
    for question, answer in qa_pairs.items():
        similarity_score = sentence_similarity(user_message.lower(), question.lower())
        if similarity_score > max_similarity:
            max_similarity = similarity_score
            best_answer = answer
    if max_similarity >= 0.9:  # Dynamic threshold based on similarity
        return best_answer
    else:
        return "I'm sorry, I don't understand that question."


def dashboard(request):
    return render(request,'dashboard.html')

def bannergrabbing(request):
    if request.method=='POST':
        target_host=request.POST.get('target_h')
        #Define the target host and port
        # Perform banner grabbing for technology detection
        p=banner_grabbing(target_host)
        return render(request,'bannergrabbingresult.html',{'target':target_host,'p':p})
    else:
        return render(request,'bannergrabbing.html')
        # Define the target host and port
        #target_host = request.POST.get('target_h')
        # Perform banner grabbing for technology detection
        #banner_grabbing(target_host)
    """else:
        return render(request,'bannergrabbing.html',{'l',l})"""

def banner_grabbing(target_host):
    l=[]
    try:
        target_port=80
        print("target_host",target_host)
        # Create a socket object
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("client_socket")
        # Set a timeout for the connection
        client_socket.settimeout(5)
        print("timeout")
        # Connect to the target host and port
        client_socket.connect((target_host, target_port))
        print("socketconnect")
        # Send a request to the target service
        client_socket.send(b'GET / HTTP/1.1\r\nHost: ' + target_host.encode() + b'\r\n\r\n')

        # Receive the banner response
        banner = client_socket.recv(4096)

        # Decode the response
        banner_str = banner.decode()

        # Split the response into lines
        banner_lines = banner_str.split('\n')
        print("banner lines")
        # Extract specific headers for technology detection
        server_header = next((line for line in banner_lines if line.lower().startswith('server')), None)
        x_powered_by_header = next((line for line in banner_lines if line.lower().startswith('x-powered-by')), None)
        other_headers = [line for line in banner_lines if ':' in line and line.lower() not in [server_header, x_powered_by_header]]
        # Print the extracted headers
        print("[+] Technology detected for {}:{}".format(target_host, target_port))
        l.append("[+] Technology detected for {}:{}".format(target_host, target_port))
        if server_header:
            print("Server: {}".format(server_header.strip()))
            l.append("Server: {}".format(server_header.strip()))
        if x_powered_by_header:
            print("X-Powered-By: {}".format(x_powered_by_header.strip()))
            l.append("X-Powered-By: {}".format(x_powered_by_header.strip()))
        if other_headers:
            print("Other Headers:")
            for header in other_headers:
                print(header.strip())
                l.append(header.strip())

    except Exception as e:
        print("[-] Error: {}".format(e))

    finally:
        # Close the socket connection
        client_socket.close()
        return l

def securitynews(request):
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    s=news.get_news("security")
    return render(request,'securitynews.html',{'s':s})

def malwarenews(request):
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    n=news.get_news("malware")
    return render(request,'malwarenews.html',{'m':n})

def databreach(request):
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    s=news.get_news("dataBreach")
    return render(request,'databreach.html',{'s':s})


def cyberattack(request):
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    s=news.get_news("cyberAttack")
    return render(request,'cyberattack.html',{'s':s})

def phishinglist(request):
    from urllib.parse import urlparse
    import pandas as pd 
    if request.method=='POST':
        def extract_website(link):
            parsed_url = urlparse(link)
            if parsed_url.netloc:
                return parsed_url.netloc
            else:
                return parsed_url.path.split('/')[0]
        # Example usage:
        link =request.POST.get('target') 
        website = extract_website(link)
        print(website)  # Output: www.example.com
        result='Not Phishing'
        df = pd.read_csv('phishing_site_urls.csv',engine="python")
        dff=df['URL']
        df.columns=df.iloc[0,:]
        df=df.iloc[1:,:]
        for x in dff:
            if website in x :
                result='Phishing website'
                break
        print("Result",result)
        return render(request,'phishinglist.html',{'result':result,'target':link})
    else:
        return render(request,'phishinglist.html')

def verifyotp(request):
    if request.method=='POST':
        n=request.POST.get('nm')
        print("name")
        e=request.POST.get('em')
        print("email")
        p=request.POST.get('pw')
        print(p)
        en=request.POST.get('enter_ot')
        print(en)
        orr=request.POST.get('or_ot')
        print(orr)
        if en == orr:
            if user_register.objects.filter(email=ema).exists():
                return render(request,'signin.html',{'msg':1})
            else:
                x=user_register()
                x.name=n
                x.email=e
                x.password=p
                x.confirmpassword=p
                x.save()
                msg="User successfully register"
                return redirect('/signin')
        else:
            msg="OTP does not match"
            return render(request,'signin.html',{'msg':msg})
    else:
        return render(request,'verifyotp.html')


def signup1(request):
    """if request.method=="POST":
        n=request.POST.get('nm')
        e=request.POST.get('em')
        p=request.POST.get('pw')
        en=request.POST.get('enter_ot')
        orr=request.POST.get('or_ot')
        if en == orr:
            x=user_register()
            x.name=n
            x.email=e
            x.password=p
            x.save()
            msg="User successfully register"
            return render(request,'signin.html',{'msg':"user register successfully"})
        else:
            msg="OTP does not match"
            return render(request,'signup1.html',{'msg':msg})"""
    return render(request,'signup1.html')

def temp(request):
    return render(request,'temp.html')