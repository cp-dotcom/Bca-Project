import datetime
from django.contrib import auth
from django.contrib.auth.decorators import login_required

from django.core.files.storage import FileSystemStorage
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect

# Create your views here.
from myapp.models import *


def logout(request):
    auth.logout(request)
    return render(request,'index.html')

def login(request):
    auth.logout(request)
    return render(request,'index.html')

def login_post(request):
    username = request.POST['Name']
    password = request.POST['Password']
    a = login_table.objects.filter(username=username, password=password)

    if a.exists():
        b = login_table.objects.get(username=username, password=password)
        request.session['lid'] = b.id

        if b.type == 'admin':
            auth.login(request, auth.authenticate(username='admin', password='admin'))
            return JsonResponse({"status": "success", "redirect_url": "/admin_home", "message": "sucessfull to login...!"})

        elif b.type == "officer":
            auth.login(request, auth.authenticate(username='admin', password='admin'))
            return JsonResponse({"status": "success", "redirect_url": "/officer_home", "message": "Welcome, Officer!"})

        else:
            return JsonResponse({"status": "error", "message": "Invalid credentials. Please try again."})
    else:
        return JsonResponse({"status": "error", "message": "Invalid username or password."})

@login_required(login_url='/')
def admin_home(request):
    ob = user_table.objects.all()
    user_count = ob.count()
    request.session['user_count'] = user_count
    print(request.session['user_count'])

    c=complaint_table.objects.all()

    c_count=c.count()
    request.session['c_count']=c_count
    print(request.session['c_count'])

    a=department_table.objects.all()

    department_count=a.count()
    request.session['department_count']=department_count

    x= emergency_rescue_team_table.objects.all()

    emergency_rescue_team_count = x.count()
    request.session['emergency_rescue_team_count'] = emergency_rescue_team_count

    p = officer_table.objects.all()

    officer_table_count = p.count()
    request.session['officer_table_count'] = officer_table_count



    return  render(request,'admin/index1.html',{'user':ob,'c_count':c_count})




@login_required(login_url='/')
def managedepartment(request):
    ob=department_table.objects.all()
    return  render(request,'admin/view department.html',{"val":ob})
def managedepartment_delete(request,id):
    ob=department_table.objects.get(id=id).delete()
    return HttpResponse('''<script>window.location='/managedepartment'</script>''')

@login_required(login_url='/')
def admin_add_department(request):
    return  render(request,'admin/add_department.html')

def admin_add_department_POST(request):
    name=request.POST['textfield']

    a=department_table()
    a.name=name
    a.save()
    return HttpResponse('''<script>alert('success');window.location='/managedepartment'</script>''')

@login_required(login_url='/')
def admin_change_password(request):
    return  render(request,'admin/change password.html')

def admin_change_password_POST(request):
    old=request.POST['textfield']
    new=request.POST['textfield2']
    confirm=request.POST['textfield3']



@login_required(login_url='/')
def admin_emergency_number_add(request):
    return render(request,'admin/emergency number add.html')

def admin_emergency_number_add_POST(request):
    number=request.POST['textfield']
    place=request.POST['textfield2']
    name=request.POST['textfield3']
    a=emergency_number_table()
    a.number=number
    a.place=place
    a.name=name
    a.save()
    return HttpResponse('''<script>alert('success');window.location='/admin_home'</script>''')



@login_required(login_url='/')
def admin_emergency_number_view(request):
    a=emergency_number_table.objects.all()
    return render(request,'admin/emergency number view.html',{'data':a})

def admin_emergency_number_view_delete(request,id):
    ob=emergency_number_table.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('deleted..');window.location='/admin_emergency_number_view'</script>''')


# def admin_emergency_number_view_POST(request):
@login_required(login_url='/')
def edit_admin_emergency_number_view(request,id):
      request.session['id']=id
      ob=emergency_number_table.objects.get(id=id)
      return render(request,'admin/edit emergency number.html',{'data':ob})

def edit_admin_emergency_number_view_POST(request):
    number=request.POST['number']
    place=request.POST['place']
    name=request.POST['name']

    C=emergency_number_table.objects.get(id=request.session['id'])
    C.number=number
    C.place=place
    C.name=name
    C.save()
    return HttpResponse('''<script>alert('edited..');window.location='/admin_emergency_number_view'</script>''')







@login_required(login_url='/')
def admin_emergency_rescue_team_add(request):

    return render(request,'admin/emergency rescue team_add.html')

# def admin_emergency_number_view(request,id):
#     a=emergency_rescue_team_table.objects.get(id=id)
#
#     return render(request,'admin/emergency rescue team_edit.html',{'data':a})

# def admin_emergency_number_view(request):
#     a=emergency_rescue_team_table.objects.get(id=id)
#
#     return render(request,'admin/emergency rescue team_edit.html')

# def admin_emergency_number_view(request):
#     # a=emergency_rescue_team_table.objects.get(id=id)
#     data=emergency_number_table()
#
#     return render(request,'admin/emergency number view.html',)
@login_required(login_url='/')
def admin_emergency_rescue_team_edit(request,id):
    request.session['resid']=id
    return render(request, 'admin/emergency rescue team_edit.html')

def admin_emergency_rescue_team_edit_POST(request):
    id=request.session['resid']
    name=request.POST['textfield']
    email=request.POST['textfield2']
    phone=request.POST['textfield3']
    place = request.POST['textfield4']
    latitude = request.POST['textfield5']
    longitude = request.POST['textfield6']




    obb=emergency_rescue_team_table.objects.get(id=id)
    obb.name=name
    obb.email=email
    obb.phone=phone
    obb.place=place
    obb.latitude=latitude
    obb.longitude=longitude
    obb.save()

    return HttpResponse('''<script>alert("success");window.location='/adminadmin_emergency_rescue_team_view_emergency_rescue_team_view'</script>''')




def admin_emergency_rescue_team_add_POST(request):
    name=request.POST['textfield']
    email=request.POST['textfield2']
    phone=request.POST['textfield3']
    place = request.POST['textfield4']
    latitude = request.POST['textfield5']
    longitude = request.POST['textfield6']
    Username = request.POST['uname']
    Password = request.POST['textfield8']

    ob = login_table()
    ob.username = Username
    ob.password = Password
    ob.type = "emergency_rescue_team"
    ob.save()

    obb=emergency_rescue_team_table()
    obb.LOGIN=ob
    obb.name=name
    obb.email=email
    obb.phone=phone
    obb.place=place
    obb.latitude=latitude
    obb.longitude=longitude
    obb.save()

    return HttpResponse('''<script>alert("success");window.location='/admin_emergency_rescue_team_view'</script>''')
@login_required(login_url='/')
def admin_emergency_rescue_team_view(request):
    a=emergency_rescue_team_table.objects.all()
    return render(request,'admin/emergency rescue team_view.html',{"val":a})




@login_required(login_url='/')
def admin_officer_add(request):
    ob=department_table.objects.all()
    return render(request,'admin/officer add.html',{"dept":ob})

def admin_officer_add_POST(request):
    department=request.POST['n1']
    license=request.POST['textfield2']
    name=request.POST['textfield3']
    email = request.POST['textfield4']
    phone = request.POST['textfield5']
    lat = request.POST['lat']
    lon = request.POST['lon']
    Username=request.POST['uname']
    Password=request.POST['textfield8']

    ob=login_table()
    ob.username=Username
    ob.password=Password
    ob.type="officer"
    ob.save()

    obb=officer_table()
    obb.LOGIN=ob
    obb.DEPARTMENT_id=department
    obb.license=license
    obb.name=name
    obb.email=email
    obb.phone=phone
    obb.lat=lat
    obb.lon=lon
    obb.save()

    return HttpResponse('''<script>alert("success");window.location='/admin_officer_view'</script>''')



@login_required(login_url='/')
def admin_officer_complaint(request):
    ob = officer_complaint_table.objects.all()
    return render(request,'admin/officer complaint.html',{"val":ob})

@login_required(login_url='/')
def off_reply(request,id):
    a=officer_complaint_table.objects.get(id=id)
    return render(request,'admin/officer_reply.html',{'data':a})

def off_reply_post(request):
    id=request.POST['id']
    r=request.POST['r']
    a=officer_complaint_table.objects.get(id=id)
    a.reply=r
    a.save()
    return redirect('/admin_officer_complaint')

@login_required(login_url='/')
def admin_officer_view(request):
    ob = officer_table.objects.all()
    return render(request,'admin/officer view.html',{"val":ob})


def admin_officer_view_delete(request,id):
    ob=officer_table.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('deleted..');window.location='/admin_officer_view'</script>''')
@login_required(login_url='/')
def admin_officer_view_edit(request,id):
    ob=department_table.objects.all()
    a=officer_table.objects.get(id=id)
    request.session['offid'] = id
    return render(request,'admin/edit_staff.html',{'data':a,'val':ob})

def admin_officer_view_edit_POST(request):
    id = request.session['offid']
    department=request.POST['n1']
    license=request.POST['textfield2']
    name=request.POST['textfield3']
    email = request.POST['textfield4']
    phone = request.POST['textfield5']
    lat= request.POST['lat']
    lon = request.POST['lon']


    ob=officer_table.objects.get(id=id)
    ob.DEPARTMENT_id=department
    ob.license=license
    ob.name=name
    ob.email=email
    ob.phone=phone
    ob.save()

    return HttpResponse('''<script>alert("success");window.location='/admin_officer_view'</script>''')

@login_required(login_url='/')
def admin_sender_reply2(request,id):
    request.session['rid']=id
    return render(request,'admin/sender reply2.html')



def admin_sender_reply2_POST(request):
    reply=request.POST['textfield']
    ob=complaint_table.objects.get(id=request.session['rid'])
    ob.reply=reply
    ob.save()

    return HttpResponse('''<script>alert("success");window.location='/admin_view_complaint'</script>''')

@login_required(login_url='/')
def admin_view_emergency_alert(request):
    ob = emergency_alert_table.objects.all()
    return render(request,'admin/view emergency alert.html',{"val":ob})
@login_required(login_url='/')
def admin_feedback(request):
    bc= feedback_table.objects.all()
    return render(request,'admin/view feedback.html',{"val":bc})
@login_required(login_url='/')
def admin_request(request):
    return render(request,'admin/view request.html')
@login_required(login_url='/')
def admin_rescue_notification(request):
    return render(request,'admin/view rescue notification.html')

@login_required(login_url='/')
def admin_user(request):
    ob = user_table.objects.all()
    return render(request,'admin/view user.html',{"val":ob})
@login_required(login_url='/')
def admin_view_complaint(request):
    ob=complaint_table.objects.all()
    return render(request,'admin/viewcomplaint.html',{'val':ob})

@login_required(login_url='/')
def admin_department(request):
    return render(request,'admin/view department.html')


def admin_alert(request):
    ob = complaint_table.objects.all()
    return render(request,'admin/view admin_alert.html')

@login_required(login_url='/')
def admin_officer_complaint(request):
    ob = officer_complaint_table.objects.all()
    return render(request,'admin/officer complaint.html',{'val':ob})


def admin_delete_emergency_rescue_team(request,id):
    ob = emergency_rescue_team_table.objects.get(id = id)
    ob.delete()
    ob.LOGIN.delete()
    return redirect('/admin_emergency_rescue_team_view')





#
#
# def admin_complaints_reply(request,id):
#     request.session['rid']=id
#     return render(request,'officer_reply')
#
#
#
# def admin_sender_reply2_POST(request):
#     reply=request.POST['textfield']
#     ob=complaint_table.objects.get(id=request.session['rid'])
#     ob.reply=reply
#     ob.save()
#
#     return HttpResponse('''<script>alert("success");window.location='/admin_view_complaint'</script>''')


@login_required(login_url='/')
def officer_change_password(request):
    return  render(request,'officer/change password.html')

@login_required(login_url='/')
def Officer_number_view(request):
    a=emergency_number_table.objects.all()
    return render(request,'officer/number view.html',{'data':a})
@login_required(login_url='/')
def officer_emergency_number_add(request):
    ob = emergency_number_table.objects.all()
    return render(request,'officer/emergency number add.html',{"val":ob})

def officer_emergency_number_add_POST(request):
    number=request.POST['textfield']
    place=request.POST['textfield2']
    name=request.POST['textfield3']

    obb=emergency_number_table()
    obb.number=number
    obb.place=place
    obb.name=name
    obb.save()

    return HttpResponse('''<script>alert("success");window.location='/Officer_number_view'</script>''')


@login_required(login_url='/')
def off_complaint(request):
    ob = officer_complaint_table.objects.all()
    return render(request,'officer/officer complaint.html',{"val":ob})
@login_required(login_url='/')
def offer_com_reply(request,id):
    request.session['cid']=id
    ob=officer_complaint_table.objects.get(id=request.session['cid'])
    return render(request,'officer/sender reply2.html',{"val":ob})


def offer_com_reply_POST(request):
    reply=request.POST['textfield']
    ob=officer_complaint_table.objects.get(id=request.session['cid'])
    ob.reply=reply
    ob.save()
    return HttpResponse('''<script>alert("success");window.location='/off_complaint'</script>''')



@login_required(login_url='/')
def edit_officer_emergency_number_view(request,id):
      request.session['id']=id
      ob=emergency_number_table.objects.get(id=id)
      return render(request, 'officer/edit officer emergency number.html', {'data':ob})

def edit_officer_emergency_number_view_POST(request):
    number=request.POST['number']
    place=request.POST['place']
    name=request.POST['name']

    C=emergency_number_table.objects.get(id=request.session['id'])
    C.number=number
    C.place=place
    C.name=name
    C.save()
    return HttpResponse('''<script>alert('edited..');window.location='/Officer_number_view'</script>''')








@login_required(login_url='/')
def officer_view_emergency_alert(request):
    ob = emergency_alert_table.objects.all()
    return render(request, 'officer/view_emergency_alert.html', {"val":ob})

@login_required(login_url='/')
def officer_rescue_notification(request):
    a=rescue_notification_table.objects.all()
    return render(request, 'officer/view_rescue_notification.html',{'data':a})


@login_required(login_url='/')
def officer_home(request):
    return  render(request,'officer/index.html')





from django.shortcuts import render
from .models import user_table, complaint_table, department_table, emergency_rescue_team_table, officer_table

def admin2(request):
    ob = user_table.objects.all()

    user_count = ob.count()
    request.session['user_count'] = user_count
    print(request.session['user_count'])

    c = complaint_table.objects.all()

    c_count = c.count()
    request.session['c_count'] = c_count
    print(request.session['c_count'])

    a = department_table.objects.all()

    department_count = a.count()
    request.session['department_count'] = department_count

    x = emergency_rescue_team_table.objects.all()

    emergency_rescue_team_count = x.count()
    request.session['emergency_rescue_team_count'] = emergency_rescue_team_count

    p = officer_table.objects.all()

    officer_table_count = p.count()
    request.session['officer_table_count'] = officer_table_count

    return render(request, 'admin/index1.html', {'user':ob,'c_count':c_count})






def android_login(request):
    username=request.POST['username']
    password=request.POST['password']

    a=login_table.objects.filter(username=username,password=password)
    if a.exists():
        b = login_table.objects.get(username=username, password=password)
        if b.type == 'emergency_rescue_team':
            return JsonResponse({'status':'ok','lid':str(b.id),'type':b.type})
        elif b.type == "user":

            return JsonResponse({'status':'ok','lid':str(b.id),'type':b.type})
        else:
            return JsonResponse({'status':'notok'})
    else:
        return JsonResponse({'status': 'notok'})




def user_send_complaint(request):
    lid=request.POST['lid']
    com=request.POST['com']

    a=complaint_table()
    a.USER=user_table.objects.get(LOGIN_id=lid)
    a.complaint=com
    a.reply='pending'
    a.date=datetime.datetime.now().today()
    a.save()
    return JsonResponse({'status':'ok'})


# def user_view_complaint(request):
#     lid=request.POST['lid']
#     l=[]
#     a=complaint_table.objects.filter(USER__LOGIN_id=lid)
#
#     for i in a:
#         l.append({'id':i.id,'DEPARTMENT':i.DEPARTMENT.name,'complaint':i.complaint,'image':i.image.url,'date':str(i.date),'reply':i.reply})
#     print(l)
#     return JsonResponse({'status': 'ok',"data":l})



def user_view_complaint(request):
    lid = request.POST['lid']
    l = []

    # Query the complaints by user login id
    a = complaint_table.objects.filter(USER__LOGIN_id=lid)

    for i in a:
        # Safely handle possible None values for image and reply fields
        image_url = i.image.url if i.image else ""  # If image is None, use empty string
        reply_text = i.reply if i.reply else ""  # If reply is None, use empty string

        l.append({
            'id': i.id,
            'DEPARTMENT': i.DEPARTMENT.name,
            'complaint': i.complaint,
            'image': image_url,
            'date': str(i.date),
            'reply': reply_text
        })

    print(l)
    return JsonResponse({'status': 'ok', "data": l})


def user_send_feedback(request):
    lid=request.POST['lid']
    feedback=request.POST['feedback']
    rating=request.POST['rating']

    a=feedback_table()
    a.USER=user_table.objects.get(LOGIN_id=lid)
    a.feedback=feedback
    a.rating=rating
    a.date=datetime.datetime.now().strftime("%Y-%m-%d")
    a.save()
    return JsonResponse({'status':'ok'})


def user_send_emergency_message(request):
    lid = request.POST['lid']
    emergency_message = request.POST['emergency_message']

    a = emergency_message()
    a.USER = user_table.objects.get(LOGIN_id=lid)
    a.emergency_message = emergency_message
    a.reply = 'pending'
    a.date = datetime.datetime.now().today()
    a.save()
    return JsonResponse({'status': 'ok'})



def user_send_request(request):
    lid=request.POST['lid']
    rid=request.POST['rid']
    request=request.POST['request']

    a=request_table()
    a.USER=user_table.objects.get(LOGIN_id=lid)
    a.RESCUE_TEAM=emergency_rescue_team_table.objects.get(id=rid)
    a.request=request
    a.status='pending'
    a.date=datetime.datetime.now().today()
    a.save()
    return JsonResponse({'status':'ok'})


def resueue_team_view(request):
    l=[]
    a=emergency_rescue_team_table.objects.all()

    for i in a:
        l.append({'id':i.id,'name':i.name,'email':i.email,'phone':i.phone,'place':i.place,'latitude':i.latitude,'longitude':i.longitude,'LOGIN':str(i.LOGIN.id)})
    return JsonResponse({'status': 'ok',"data":l})









def view_emergency_number(request):
    l=[]
    a=emergency_number_table.objects.all()

    for i in a:
        l.append({'id':i.id,'number':i.number,'place':i.place,'name':i.name})
    return JsonResponse({'status': 'ok',"data":l})




def user_view_request(request):
    LID=request.POST['lid']
    l=[]
    a=request_table.objects.filter(USER__LOGIN__id=LID)
    print(a,"kkkkkkkkkkkkkkkkkkkkkk")
    for i in a:
        l.append({'id':i.id,'USER':i.RESCUE_TEAM.name,'DATE':str(i.date),'request':i.request,'status':i.status,'latitude':i.RESCUE_TEAM.latitude,'longitude':i.RESCUE_TEAM.longitude})
    return JsonResponse({'status': 'ok',"data":l})

def user_view_requestfromr(request):
    LID=request.POST['lid']
    rID=request.POST['rid']
    l=[]
    a=request_table.objects.filter(USER__LOGIN__id=LID,RESCUE_TEAM__id=rID)
    print(a,"kkkkkkkkkkkkkkkkkkkkkk")
    for i in a:
        l.append({'id':i.id,'USER':i.RESCUE_TEAM.name,'DATE':str(i.date),'request':i.request,'status':i.status,'latitude':i.RESCUE_TEAM.latitude,'longitude':i.RESCUE_TEAM.longitude})
    return JsonResponse({'status': 'ok',"data":l})



def user_view_notification(request):

    l=[]
    a=rescue_notification_table.objects.all()

    for i in a:
        l.append({'id':i.id,'EMERGENCY_RESCUE':i.EMERGENCY_RESCUE.name,'notification':i.notification,'date':i.date})
    return JsonResponse({'status': 'ok',"data":l})





def user_viewchat(request):
    fromid = request.POST["from_id"]
    toid = request.POST["to_id"]

    # Filter and sort the queryset by date and time in ascending order
    res = Chat.objects.filter(Q(FROMID=fromid, TOID=toid) | Q(FROMID=toid, TOID=fromid)).order_by('id')

    l = []

    for i in res:
        l.append({
            "id": i.id,
            "msg": i.message,
            "from": i.FROMID.id,  # Convert to primary key
            "date": i.date.strftime('%Y-%m-%d %H:%M:%S'),  # Format date as a string
            "to": i.TOID.id  # Convert to primary key
        })
    print(l)

    return JsonResponse({"status": "ok", 'data': l})


import  datetime

def user_sendchat(request):
    from_id = request.POST['from_id']
    to_id = request.POST['to_id']
    msg = request.POST['message']

    # try:
    if True:
        print(request.POST)
        from_login = login_table.objects.get(pk=from_id)
        to_login = login_table.objects.get(pk=to_id)

        c = Chat()
        c.FROMID = from_login
        c.TOID = to_login
        c.message = msg
        c.date = datetime.datetime.now()
        c.save()
        print(c)
        return JsonResponse({'status': "ok"})


def emergency_view_request(request):
    LID=request.POST['lid']
    print(LID,"llllllllllllllllllllll")
    l=[]
    a=request_table.objects.filter(RESCUE_TEAM__LOGIN_id=LID)
    print(a,"kkkkkkkkkkkkkkkkkkkkkk")
    for i in a:
        print(i.USER.LOGIN.id, "ooooooooooooooooooooooooooooooooooooooo")
        l.append({"loid":i.USER.LOGIN.id,'id':i.id,'USER':i.USER.name,'DATE':str(i.date),'request':i.request,'status':i.status})
    return JsonResponse({'status': 'ok',"data":l})


def accept_request(request):
    rid=request.POST['rid']
    ob=request_table.objects.get(id=rid)
    ob.status="accepted"
    ob.save()
    return JsonResponse({'status': 'ok'})


def reject_request(request):
    rid=request.POST['rid']
    ob=request_table.objects.get(id=rid)
    ob.status="rejected"
    ob.save()
    return JsonResponse({'status': 'ok'})


def emg_viewchat(request):
    fromid = request.POST["from_id"]
    toid = request.POST["to_id"]

    res = Chat.objects.filter(Q(FROMID=fromid, TOID=toid) | Q(FROMID=toid, TOID=fromid)).order_by('id')

    l = []

    for i in res:
        l.append({
            "id": i.id,
            "msg": i.message,
            "from": i.FROMID.id,  # Convert to primary key
            "date": i.date.strftime('%Y-%m-%d %H:%M:%S'),  # Format date as a string
            "to": i.TOID.id  # Convert to primary key
        })
    print(l)

    return JsonResponse({"status": "ok", 'data': l})


import  datetime

def emg_sendchat(request):
    from_id = request.POST['from_id']
    to_id = request.POST['to_id']
    msg = request.POST['message']

    # try:
    if True:
        print(request.POST)
        from_login = login_table.objects.get(pk=from_id)
        to_login = login_table.objects.get(pk=to_id)

        c = Chat()
        c.FROMID = from_login
        c.TOID = to_login
        c.message = msg
        c.date = datetime.datetime.now()
        c.save()
        print(c)
        return JsonResponse({'status': "ok"})

def updatelocation(request):
    print(request.POST)
    lat1 = float(request.POST['lat'])
    lon1 = float(request.POST['lon'])
    lid = float(request.POST['lid'])

    ob = location_table.objects.get(LOGIN__id=lid)
    ob.latitude = lat1
    ob.longitude = lon1
    ob.save()
    print("111111111111111111111111")
    return JsonResponse({"status": "ok"})
    #     except Exception as e:
    #         try:
    #             ob = location_table()
    #             ob.CONDUCTOR = conductortable.objects.get(LOGIN__id=lid)
    #             ob.latitude = lat1
    #             ob.longitude = lon1
    #             ob.save()
    #             return JsonResponse({"status": "ok"})
    #         except Exception as e:
    #             print(e, "22222222222222222222222222")
    #             return JsonResponse({"status": "na"})
    # else:
    #     from math import sin, cos, sqrt, atan2, radians
    #     ob = bookingtable.objects.filter(USER__LOGIN__id=lid)
    #     r = []
    #     for i in ob:
    #         lat2 = float(i.tostop.latitude)
    #         lon2 = float(i.tostop.longitude)
    #         # Approximate radius of earth in km
    #         R = 6373.0
    #
    #         # lat1 = radians(lat1)
    #         # lon1 = radians(lon1)
    #         # lat2 = radians(lat2)
    #         # lon2 = radians(lon2)
    #
    #         dlon = lon2 - lon1
    #         dlat = lat2 - lat1
    #
    #         a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    #         c = 2 * atan2(sqrt(a), sqrt(1 - a))
    #
    #         distance = R * c
    #
    #         if distance < 1000:
    #             return JsonResponse({"status": "stop"})
    #         print("3333333333333333333333333")
    #     else:
    #         return JsonResponse({"status": "na"})
    #
    #


from django.http import JsonResponse
import datetime

# def updatelocation(request):
#     print(request.POST)
#
#     try:
#         lat = request.POST['latitude']
#         lon = request.POST['longitude']
#     except KeyError:
#         lat = request.POST['lat']
#         lon = request.POST['lon']
#
#     lid = request.POST['lid']
#
#     lob = location_table.objects.filter(LOGIN__id=lid).first()
#
#     if not lob:
#         lob = location_table()  # Create a new location record if not found
#
#     # Assign staff details and update the latitude, longitude, and date
#     lob.LOGIN = login_table.objects.get(id=lid)
#     lob.latitude = lat
#     lob.longitude = lon
#     lob.date = datetime.datetime.today()
#
#     # Save the updated or new record
#     lob.save()
#
#     # Return a JsonResponse indicating successful update
#     return JsonResponse({'task': 'ok'})



from django.http import JsonResponse
import datetime
from .models import login_table, location_table


def updatelocation(request):
    print(request.POST)

    try:
        # Get latitude and longitude from POST data
        lat = request.POST['latitude']
        lon = request.POST['longitude']
    except KeyError:
        # Handle case where 'latitude' or 'longitude' might be missing
        lat = request.POST['lat']
        lon = request.POST['lon']

    lid = request.POST['lid']  # The login ID to find the corresponding user

    try:
        # Try to find an existing location record for the given login ID
        location = location_table.objects.filter(LOGIN__id=lid).first()

        if not location:
            # If no record exists, create a new location record
            location = location_table()
            location.LOGIN = login_table.objects.get(id=lid)

        # Update latitude and longitude fields
        location.latitude = lat
        location.longitude = lon
        location.date = datetime.datetime.today()  # Optionally add a timestamp if needed

        # Save the updated or newly created location record
        location.save()

        # Return a success response
        return JsonResponse({'task': 'ok'})

    except login_table.DoesNotExist:
        # If no matching login record is found, return an error message
        return JsonResponse({'task': 'error', 'message': 'Login ID not found'})

    except Exception as e:
        # Catch any other unexpected errors
        return JsonResponse({'task': 'error', 'message': str(e)})


def locationupdate(request):
    lid=request.POST['lid']
    latitude=request.POST['latitude']
    longitude=request.POST['longitude']
    a=location_table.objects.filter(id=lid).update(latitude=latitude,longitude=longitude)
    return JsonResponse({'status': 'ok'})


def user_register(request):
    name=request.POST['name']
    email=request.POST['email']
    pin=request.POST['pin']
    place=request.POST['place']
    post=request.POST['post']
    photo=request.FILES['photo']
    password=request.POST['password']
    fs=FileSystemStorage()
    fp=fs.save(photo.name,photo)


    a=login_table()
    a.password=password
    a.username=email
    a.type='user'
    a.save()

    b=user_table()
    b.LOGIN=a
    b.name=name
    b.email=email
    b.pin=pin
    b.place=place
    b.post=post
    b.photo=fp
    b.save()
    return JsonResponse({'status':'ok'})





from django.http import JsonResponse
from .models import login_table, location_table
import datetime


def tracklocation(lid, latitude, longitude):
    try:
        # Retrieve the login object using the provided lid (Login ID)
        login = login_table.objects.get(id=lid)

        # Try to find the existing location record for this login ID
        location, created = location_table.objects.get_or_create(LOGIN=login)

        # Update the latitude and longitude
        location.latitude = latitude
        location.longitude = longitude
        location.date = datetime.datetime.now()  # Optionally update the date

        # Save the updated location record
        location.save()

        return JsonResponse({'task': 'ok'})

    except login_table.DoesNotExist:
        # If no login record is found
        return JsonResponse({'task': 'error', 'message': 'Login ID not found'}, status=404)

    except Exception as e:
        # Handle any other exceptions
        return JsonResponse({'task': 'error', 'message': str(e)}, status=500)


def tracklocation(request):
    # Get data from the POST request
    try:
        latitude = float(request.POST['latitude'])
        longitude = float(request.POST['longitude'])
        lid = request.POST['lid']
    except KeyError:
        return JsonResponse({'task': 'error', 'message': 'Missing parameters'}, status=400)

    # Call the update_location function
    return tracklocation(lid, latitude, longitude)


def ert_track_user_complaint(request):
    a = complaint_table.objects.all()

    l = []

    for i in a:
        user = i.USER

        login_id = user.LOGIN

        location = location_table.objects.filter(LOGIN=login_id).first()  # Fetch location, if exists

        l.append({
            'id': i.id,
            'USER': user.name,
            'complaint': i.complaint,
            'image': i.image.url,
            'date': i.date,
            'reply': i.reply,
            'latitude': location.latitude if location else None,
            'longitude': location.longitude if location else None
        })
    print(l,'locationnnn')
    return JsonResponse({'task': 'ok','data':l})






def emg_send_notification(request):
    lid=request.POST['lid']
    notification=request.POST['notification']

    a=rescue_notification_table()
    a.EMERGENCY_RESCUE=emergency_rescue_team_table.objects.get(LOGIN_id=lid)
    a.notification=notification
    a.date=datetime.datetime.now().today()
    a.save()
    return JsonResponse({'status':'ok'})



# def prediction(request):
#     img=req
#     return  render(request,'')

from .predictioncnn import predictcnn
def user_send_public_complaints(request):
    print(request.FILES,"==================")
    userlid=request.POST["lid"]
    comp=request.POST["com"]
    image=request.FILES["image"]
    # lat=request.POST["lat"]

    # lon=request.POST["long"]
    fs=FileSystemStorage()
    fsave=fs.save(image.name,image)

    res = predictcnn(r"C:\Users\prasa\Downloads\Copy of quickfixsorter\quickfixsorter\media\\" + fsave)
    print(res, "==========================",fsave)
    arr = ["KSEB", "MUNICIPALITY", "EMERGENCY UNIT", "PWD", "WATER AUTHORITY"]
    # if res[0] == 0:
    # p = arr[0]
    # elif res[0] == 1:
    #     p = arr[1]
    # elif res[0] == 2:
    #     p = arr[2]
    # elif res[0] == 3:
    #     p = "invalid"
    # elif res[0] == 4:
    #     p = arr[3]
    # elif res[0] == 5:
    #     p = arr[4]
    if res == 'e':
        p = arr[0]
    elif res == "G":
        p = arr[1]
    elif res == 'h':
        p = arr[2]
    elif res == 'r':
        p = arr[3]
    elif res == 'w':
        p = arr[4]
    elif res == 'others':
        p = 'others'
    else:
        print("jjjjjjjjjjjjjjjjjjjjjjjjjjjjjj")
        p = "invalid"
    if p != "invalid":
        # q = "SELECT * FROM `department` where `name`=%s"
        q = department_table.objects.filter(name__contains=p)
        print(q,"lllllllllllllll")
        # dep = selectone(q, p)
        # print(q[0].deptname, "===================================")
        # qry = "INSERT INTO `complaint`VALUES(NULL,%s,%s,CURDATE(),%s,'pending',%s,%s)"
        # val = (lid, dep['dp_id'], fn, LATTITUDE, LONGITUDE)
        # iud(qry, val)lla

        pp=q[0].id
        print(pp,"kkkkkkkkkkkkkkk")
        ob = complaint_table()
        ob.USER = user_table.objects.get(LOGIN=userlid)
        ob.DEPARTMENT= department_table.objects.get(id=q[0].id)
        ob.complaint = comp
        ob.image = fsave
        ob.date = datetime.datetime.now().date()
        ob.reply = "pending"
        # ob.status = "pending"
        ob.save()

        zz=department_table.objects.get(id=q[0].id)

        return JsonResponse({"status": "ok","result":zz.name})
    else:
        return JsonResponse({"status": "invalid"})

def User_send_emergency_alert(request):
    print(request.POST)
    lid=request.POST['lid']
    lat=request.POST['lat']
    lon=request.POST['lon']
    ob=emergency_alert_table()
    ob.message='alert send'
    ob.date=datetime.datetime.today().now()
    ob.USER=user_table.objects.get(LOGIN_id=lid)
    ob.lat=lat
    ob.lon=lon
    ob.save()
    return JsonResponse({"status": "ok"})


