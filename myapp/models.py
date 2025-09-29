from django.db import models

# Create your model
class login_table(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class user_table(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    photo=models.CharField(max_length=100)

class feedback_table (models.Model):
     USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
     feedback = models.CharField(max_length=100)
     date = models.CharField(max_length=100)
     rating= models.CharField(max_length=100)

class department_table (models.Model):
     name = models.CharField(max_length=100)

class complaint_table (models.Model):
     USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
     DEPARTMENT = models.ForeignKey(department_table, on_delete=models.CASCADE)
     complaint = models.CharField(max_length=100)
     image = models.FileField()
     date = models.DateField()
     reply = models.CharField(max_length=100)

class officer_table (models.Model):
     LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
     DEPARTMENT = models.ForeignKey(department_table, on_delete=models.CASCADE)
     license = models.CharField(max_length=100)
     name = models.CharField(max_length=100)
     email = models.CharField(max_length=100)
     phone = models.CharField(max_length=100)
     lat=models.CharField(max_length=100)
     lon=models.CharField(max_length=100)

class officer_complaint_table (models.Model):
     OFFICER = models.ForeignKey(officer_table, on_delete=models.CASCADE)
     USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
     date = models.CharField(max_length=100)
     status = models.CharField(max_length=100)
     complaint= models.CharField(max_length=100)
     reply = models.CharField(max_length=100)



class emergency_rescue_team_table (models.Model):
      LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
      name = models.CharField(max_length=100)
      email = models.CharField(max_length=100)
      phone = models.CharField(max_length=100)
      place = models.CharField(max_length=100)
      latitude = models.CharField(max_length=100)
      longitude = models.CharField(max_length=100)


class rescue_notification_table(models.Model):
    EMERGENCY_RESCUE = models.ForeignKey(emergency_rescue_team_table, on_delete=models.CASCADE)
    notification = models.CharField(max_length=100)
    date = models.CharField(max_length=100)

class emergency_number_table (models.Model):
     number = models.CharField(max_length=100)
     place = models.CharField(max_length=100)
     name = models.CharField(max_length=100)

class emergency_alert_table(models.Model):
     USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
     message = models.CharField(max_length=100)
     date = models.CharField(max_length=100)
     lat=models.CharField(max_length=100)
     lon=models.CharField(max_length=100)

class request_table(models.Model):
     RESCUE_TEAM = models.ForeignKey(emergency_rescue_team_table, on_delete=models.CASCADE)
     USER = models.ForeignKey(user_table, on_delete=models.CASCADE)
     date = models.CharField(max_length=100)
     request = models.CharField(max_length=100)
     status = models.CharField(max_length=100)


class Chat(models.Model):
    FROMID= models.ForeignKey(login_table,on_delete=models.CASCADE,related_name="Fromid")
    TOID= models.ForeignKey(login_table,on_delete=models.CASCADE,related_name="Toid")
    message=models.CharField(max_length=100)
    date=models.DateField()


class location_table(models.Model):
    LOGIN=models.ForeignKey(login_table, on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()
