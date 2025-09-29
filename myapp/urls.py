
from django.contrib import admin
from django.urls import path,include

from myapp import views

urlpatterns = [
    path('',views.login),
    path('login_post',views.login_post),
    path('logout',views.logout),
    path('admin_home',views.admin_home),


    path('admin2',views.admin2),



    path('admin_add_department',views.admin_add_department),
    path('admin_add_department_POST',views.admin_add_department_POST),

    path('admin_change_password',views. admin_change_password),
    path('admin_emergency_number_add',views.admin_emergency_number_add),
    path('admin_emergency_number_view',views.admin_emergency_number_view),
    path('admin_emergency_rescue_team_add',views.admin_emergency_rescue_team_add),
    path('admin_emergency_rescue_team_add_POST', views.admin_emergency_rescue_team_add_POST),
    path('admin_emergency_rescue_team_view', views.admin_emergency_rescue_team_view),
    path('admin_officer_add', views.admin_officer_add),
    path('admin_officer_add_POST', views.admin_officer_add_POST),

    path('admin_view_complaint', views.admin_view_complaint),
    path('admin_officer_complaint', views.admin_officer_complaint),
    path('off_reply_post', views.off_reply_post),
    path('off_reply/<id>', views.off_reply),

    path('admin_officer_view', views.admin_officer_view),
    path('admin_sender_reply2', views.admin_sender_reply2),
    path('admin_view_emergency_alert', views.admin_view_emergency_alert),
    path('admin_feedback', views.admin_feedback),
    path('admin_feedback_POST', views.admin_feedback),

    path('admin_request', views.admin_request),
    path('admin_emergency_number_add_POST', views.admin_emergency_number_add_POST),
    path('admin_rescue_notification', views.admin_rescue_notification),
    path('admin_user', views.admin_user),
    path('managedepartment', views.managedepartment),
    path('admin_view_complaint', views.admin_view_complaint),
    path('managedepartment_delete/<id>', views.managedepartment_delete),
    path('admin_emergency_number_view_delete/<id>', views.admin_emergency_number_view_delete),
    path('admin_delete_emergency_rescue_team/<id>', views.admin_delete_emergency_rescue_team),
    path('admin_emergency_rescue_team_edit/<id>', views.admin_emergency_rescue_team_edit),
    path('offer_com_reply/<id>',views.offer_com_reply),
    path('offer_com_reply_POST',views.offer_com_reply_POST),
    path('admin_emergency_rescue_team_edit_POST', views.admin_emergency_rescue_team_edit_POST),

    path('admin_officer_view_delete/<id>', views.admin_officer_view_delete),


    path('admin_officer_view_edit/<id>', views.admin_officer_view_edit),
    path('admin_officer_view_edit_POST', views.admin_officer_view_edit_POST),

    path('admin_sender_reply2/<id>', views.admin_sender_reply2),
    path('admin_sender_reply2_POST', views.admin_sender_reply2_POST),


    path('edit_admin_emergency_number_view/<id>', views.edit_admin_emergency_number_view),
    # path('admin_complaints_reply/<id>', views.admin_complaints_reply),
    path('edit_admin_emergency_number_view_POST', views.edit_admin_emergency_number_view_POST),


    path('admin_officer_view_edit_POST', views.admin_officer_view_edit_POST),





path('officer_emergency_number_add',views.officer_emergency_number_add),

path('off_complaint',views.off_complaint),

path('officer_view_emergency_alert',views.officer_view_emergency_alert),

path('officer_rescue_notification',views.officer_rescue_notification),

path('officer_home',views.officer_home),
path('Officer_number_view',views.Officer_number_view),



path('officer_emergency_number_add_POST',views.officer_emergency_number_add_POST),

# path('officr_sender_reply2', views.officr_sender_reply2),
path('android_login', views.android_login),
path('user_send_complaint', views.user_send_complaint),
path('/user_view_complaint', views.user_view_complaint),
path('/view_emergency_number', views.view_emergency_number),
path('/resueue_team_view', views.resueue_team_view),
path('/user_view_request', views.user_view_request),
path('/user_view_notification', views.user_view_notification),
path('user_send_feedback', views.user_send_feedback),
path('/user_viewchat', views.user_viewchat),
path('/user_sendchat', views.user_sendchat),
path('user_send_request', views.user_send_request),
path('/emergency_view_request', views.emergency_view_request),
path('/user_view_requestfromr', views.user_view_requestfromr),
path('/accept_request', views.accept_request),
path('/reject_request', views.reject_request),
path('emg_viewchat', views.emg_viewchat),
path('emg_sendchat', views.emg_sendchat),
path('updatelocation', views.updatelocation),
path('locationupdate', views.locationupdate),
path('/User_send_emergency_alert', views.User_send_emergency_alert),
path('tracklocation', views.tracklocation),
path('ert_track_user_complaint', views.ert_track_user_complaint),
path('emg_send_notification', views.emg_send_notification),
path('user_send_public_complaints', views.user_send_public_complaints),
path('user_register', views.user_register),
path('edit_officer_emergency_number_view/<id>', views.edit_officer_emergency_number_view),
path('edit_officer_emergency_number_view_POST', views.edit_officer_emergency_number_view_POST),

]



