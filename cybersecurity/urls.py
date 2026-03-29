"""
URL configuration for cybersecurity project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from cyberapp import views

from django.conf import settings
from django.contrib.staticfiles.urls import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path("admin/", admin.site.urls),
    path("signin_up",views.signin,name="signin_up"),
    path("forg",views.forget,name="forg"),
    path("foot",views.newfooter,name="foot"),
    path("nav",views.navbar,name="nav"),
    path("base",views.base,name="base"),
    path("about us",views.aboutus,name="about us"),
    path("contact",views.contact,name="contact"),
    path("pri",views.privacypolicy,name="pri"),
    path("help",views.helpsupport,name="help"),
    path("review",views.review,name="review"),
    path("userprofile",views.userprofile,name="userprofile"),
    path("changep",views.changepassword,name="changep"),
    path("logout",views.logout,name="logout"),
    path("changeprofile",views.changeprofile,name="changeprofile"),
    path("alrt",views.allalerts,name="alrt"),
    path("cyberatt",views.allcyber_attacks,name="cyberatt"),
    path("faqq",views.allfaq,name="faqq"),
    path("dashboard",views.dashboard,name="dashboard"),
    path("chat/",views.chat,name="chat"),
    path("laww",views.alllaws,name="laww"),
    path("lawyerr",views.alllawyer,name="lawyer"),
    path("neww",views.allnews,name="neww"),
    path("st",views.allsecurity_tips,name="st"),
    path("athreat",views.allthreats,name="athreat"),
    path("atip",views.alltips,name="atip"),
    path("detaillawyer/<int:id>",views.detaillawyers,name="detaillawyer"),
    path("detailalerts/<int:id>",views.detailalerts,name="detailalerts"),
    path("urlscanning",views.urlscanning,name="urlscanning"),
    path('signup/', views.signup, name='signup'),
    path('signup1/', views.signup1, name='signup1'),
    path('signin/', views.signin, name='signin'),
    path('domainscan', views.domainscan, name='domainscan'),
    path('ipscan', views.ipscan, name='ipscan'),
    path('rangescan', views.rangescan, name='rangescan'),
    path('rangescanresult', views.rangescanresult, name='rangescanresult'),
    path('quickscan', views.quickscan, name='quickscan'),
    path('quickscanresult', views.quickscanresult, name='quickscanresult'),
    path('whoisscan', views.whoisscan, name='whoisscan'),
    path('practice', views.practice, name='practice'),
    path('particularscan', views.particularscan, name='particularscan'),
    path('bannergrabbing', views.bannergrabbing, name='bannergrabbing'),
    path('bannergrabbingresult', views.bannergrabbingresult, name='bannergrabbingresult'),
    path('malwarenews',views.malwarenews,name='malwarenews'),
    path('securitynews',views.securitynews,name='securitynews'),
    path('databreach',views.databreach,name='databreach'),
    path('phishinglist',views.phishinglist,name='phishinglist'),
    path('verifyotp',views.verifyotp,name='verifyotp'),
    path('temp',views.temp,name='temp'),
    path('cyberattack',views.cyberattack,name='cyberattack')
]

urlpatterns+=staticfiles_urlpatterns()
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
