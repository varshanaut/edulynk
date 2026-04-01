"""
URL configuration for Edulynk project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from myapp import views

urlpatterns = [
    path('login_get/', views.login_get),
    path('logout_get/', views.logout_get),
    path('login_post/', views.login_post),
    path('admhome_get/', views.admhome_get),
    path('admviewuser_get/', views.admviewuser_get),
    path('approvestu/<id>', views.approvestu),
    path('rejectstu/<id>', views.rejectstu),
    path('admviewfeedback_get/', views.admviewfeedback_get),
    path('admviewrejecteduser_get/', views.admviewrejecteduser_get),
    path('admaddnote_get/', views.admaddnote_get),
    path('viewnote_get/', views.viewnote_get),
    path('editnote_get/<id>', views.editnote_get),
    path('dltnote_get/<id>', views.dltnote_get),
    path('editnote_post/', views.editnote_post),
    path('admaddnote_post/', views.admaddnote_post),
    path('changepass_get/', views.changepass_get),
    path('changepass_post/', views.changepass_post),
    path('admcg_get/', views.admcg_get),
    # path('admcg_post/', views.admcg_post),
    path('admviewcg_get/', views.admviewcg_get),
    path('admeditnote_get/', views.admeditnote_get),
    # path('admeditnote_post/', views.admeditnote_post),
    path('admsentry_get/<id>', views.admsentry_get),
    path('admsentry_post/', views.admsentry_post),
    path('admviewapprousers_get/', views.admviewapprousers_get),
    path('adm_view_report/<id>', views.adm_view_report),
    path('admviewaddnotes_get/', views.admviewaddnotes_get),
    path('admviewcomplaint_get/', views.admviewcomplaint_get),
    path('admaddqn_get/<id>', views.admaddqn_get),
    path('admaddqn_post/', views.admaddqn_post),
    path('admeditqn_get/<id>', views.admeditqn_get),
    path('admeditqn_post/', views.admeditqn_post),
    path('admviewqn_get/<id>', views.admviewqn_get),
    path('admdelete_qn/<id>', views.admdelete_qn),




    path('stusignup_get/', views.stusignup_get),
    path('stusignup_post/', views.stusignup_post),
    path('stuhome_get/', views.stuhome_get),
    path('stureport_get/', views.stureport_get),
    path('stufeedback_get/', views.stufeedback_get),
    path('stufeedback_post/', views.stufeedback_post),
    path('stuviewreply_get/', views.stuviewreply_get),
    path('stuuploadacademic_get/', views.stuuploadacademic_get),
    path('stuuploadacademic_post/', views.stuuploadacademic_post),
    path('stumanageprofile_get/', views.stumanageprofile_get),
    path('stueditprofile_get/', views.stueditprofile_get),
    path('stueditprofile_post/', views.stueditprofile_post),
    path('stuviewnote_get/', views.stuviewnote_get),
    path('stucomplaint_post/', views.stucomplaint_post),
    path('stucomplaint_get/', views.stucomplaint_get),
    path('stuans_get/<id>', views.stuans_get),
    path('stuans_post/', views.stuans_post),
    path('stuviewqn_get/<id>', views.stuviewqn_get),
    path('stdviewqn_get/', views.stdviewqn_get),
    path('stucg_get/', views.stucg_get),
    path('stumarks_get/', views.stumarks_get),
    path('stumarks_post/', views.stumarks_post),
    path('stuviewmarks_get/', views.stuviewmarks_get),
    path('stueditmarks_get/<id>', views.stueditmarks_get),
    path('stueditmarks_post/', views.stueditmarks_post),
    path('dltmarks_get/<id>', views.dltmarks_get),
    path('viewstuperformance_get/<id>', views.viewstuperformance_get),

    path('save_answers/', views.save_answers),
    path('s_changepass_get/', views.s_changepass_get),
    path('s_changepass_post/', views.s_changepass_post),




    path('chat1/', views.chat1),
    path('chat_view/', views.chat_view),
    path('chat_send/<msg>', views.chat_send),

    path('admchat_send/<msg>', views.admchat_send),
    path('admchat_view/', views.admchat_view),
    path('admchat1/<id>', views.admchat1),

    path('forgot_password/', views.forgot_password),
    path('forgotpassword_post/', views.forgotpassword_post),


    path('piechart_get/<id>', views.piechart_get),
    path('stuviewpiechart_get/<id>', views.stuviewpiechart_get),
    path('addartcategory_get/', views.addartcategory_get),
    path('addartcategory_post/', views.addartcategory_post),
    path('viewartcat_get/', views.viewartcat_get),
    path('editartcat_get/<id>', views.editartcat_get),
    path('editartcat_post/', views.editartcat_post),
    path('dltartcat_get/<id>', views.dltartcat_get),
    path('addcreativityqns_get/<id>', views.addcreativityqns_get),
    path('addcreativityqns_post/', views.addcreativityqns_post),
    path('viewcreativityqns/<id>', views.viewcreativityqns),
    path('editcreativityqns_get/<id>', views.editcreativityqns_get),
    path('editcreativityqns_post/', views.editcreativityqns_post),
    path('dltcreativityqns_get/<id>', views.dltcreativityqns_get),
    path('addqncat_get/', views.addqncat_get),
    path('addqncat_post/', views.addqncat_post),
    path('viewqncat_get/', views.viewqncat_get),
    path('editqncat_get/<id>', views.editqncat_get),
    path('editqncat_post/', views.editqncat_post),
    path('dltqncat_get/<id>', views.dltqncat_get),
    path('stuviewqncat_get/', views.stuviewqncat_get),
    path('stuviewartcat_get/', views.stuviewartcat_get),
    path('stuviewcreativityqn_get/<id>', views.stuviewcreativityqn_get),
    path('save_answersart/', views.save_answersart),
    path('stuviewcreativitycon_get/', views.stuviewcreativitycon_get),
    path('viewmarks_get/', views.viewmarks_get),
    path('stuviewfeedback_get/', views.stuviewfeedback_get),




]
