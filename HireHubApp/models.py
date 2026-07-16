from django.db import models
from django.utils.safestring import mark_safe
# Create your models here.
# This Is The Original File

class Country(models.Model):
    country = models.CharField(max_length=100, verbose_name='Country')

    def __str__(self):
        return f'{self.country}'

class State(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, verbose_name='Country')
    state = models.CharField(max_length=100, verbose_name='State')

    def __str__(self):
        return f'{self.state}'

class City(models.Model):
    state = models.ForeignKey(State, on_delete=models.CASCADE, verbose_name='State')
    city = models.CharField(max_length=100, verbose_name='City')

    def __str__(self):
        return f'{self.city}'

class User(models.Model):
    first_name = models.CharField(max_length=60, verbose_name='First Name')
    last_name = models.CharField(max_length=60, verbose_name='Last Name')
    email = models.EmailField(verbose_name='Email')
    password = models.CharField(max_length=14, verbose_name='Password')
    profile_image = models.ImageField(verbose_name='Profile Image', upload_to='Users-Profile')
    role = models.CharField(max_length=60, verbose_name='Role',
                            choices=[('client','Client'),
                                     ('freelancer','Freelancer'),])
    date_joined = models.DateField(verbose_name='Date Of Joining')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')

    def __str__(self):
        return  f'{self.first_name} - {self.role}'

    def ProfileImages(self):
        return mark_safe('<img src={} width="100px">'.format(self.profile_image.url))

class FreelancerProfile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='User')
    skills = models.TextField(verbose_name='Skills')
    experience = models.PositiveIntegerField(verbose_name='Experience')
    hourly_rate = models.FloatField(verbose_name='Hourly Rate')
    portfolio_link = models.URLField(verbose_name='Portfolio Link')
    bio = models.TextField(verbose_name='Bio')
    phone_number = models.CharField(verbose_name='Phone Number', max_length=10)
    address = models.TextField(verbose_name='Address')
    country = models.ForeignKey(Country, on_delete=models.CASCADE, verbose_name='Country')
    state = models.ForeignKey(State, on_delete=models.CASCADE, verbose_name='State')
    city = models.ForeignKey(City, on_delete=models.CASCADE, verbose_name='City')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')

    def __str__(self):
        return str(self.user)

class JobCategory(models.Model):
    job_name = models.CharField(max_length=100, verbose_name='Job Name')
    description = models.TextField(verbose_name='Description')
    def __str__(self):
        return f'{self.job_name}'

class Project(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Client')
    category = models.ForeignKey(JobCategory, on_delete=models.CASCADE, verbose_name='Category')
    title = models.CharField(max_length=100, verbose_name='Title')
    description = models.TextField(verbose_name='Description')
    budget = models.BigIntegerField(verbose_name='Budget')
    dead_line = models.DateField(verbose_name='Deadline')
    skills_required = models.TextField(verbose_name='Skills Required')
    status = models.CharField(max_length=50,verbose_name='Status',
                              choices= [('open','Open'),
                                        ('in_progress','In Progress'),
                                        ('completed','Completed'),])
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')
    def __str__(self):
        return f'{self.title}'

class Proposal(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='Project')
    free_lancer = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Free Lancer')
    proposal_text = models.TextField(verbose_name='Proposal Text')
    bid_amount = models.BigIntegerField(verbose_name='Bid Amount')
    delivery_days = models.IntegerField(verbose_name='Delivery Days')
    status = models.CharField(max_length=50,verbose_name='Status',
                              choices=[('pending','Pending'),
                                       ('accepted','Accepted'),
                                       ('rejected','Rejected'), ])
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')

    def __str__(self):
        return f'{self.free_lancer} - {self.project}'

class Hire(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='Project')
    free_lancer = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='free lancer')
    hiredDate = models.DateField(verbose_name='Hired Date')
    status = models.CharField(max_length=50,verbose_name='Status',
                             choices=[('active','Active'),
                                      ('completed','Completed')])

    def __str__(self):
        return f'{self.free_lancer} - {self.project}'

class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='User')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='Project')
    amount = models.BigIntegerField(verbose_name='Amount')
    payment_method = models.CharField(max_length=50,verbose_name='Payment Method',
                                     choices=[('credit_card','Credit Card'),
                                              ('debit_card','Debit Card'),
                                              ('paypal','PayPal')])
    status = models.CharField(max_length=50,verbose_name='Status',
                              choices=[('pending','Pending'),
                                       ('completed','Completed'),
                                       ('failed','Failed'),])
    payment_date = models.DateField(verbose_name='Payment Date')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')

    def __str__(self):
        return f'{self.user} - {self.amount}'

class Review(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='Project')
    client = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Client', related_name='Client_reviews')
    free_lancer = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Free Lancer', related_name='FreeLancerReviews')
    rating = models.FloatField(verbose_name='Rating')
    comment = models.TextField(verbose_name='Comment')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')
    def __str__(self):
        return f"{self.project} - {self.rating}"

class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Sender', related_name='send_Message')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Receiver', related_name='receive_Message')
    message = models.TextField(verbose_name='Message')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')

    def __str__(self):
        return f"{self.sender} - {self.receiver}"

class ContactUs(models.Model):
    name = models.CharField(verbose_name='Name', max_length=60)
    email = models.EmailField(verbose_name='Email')
    phone_number = models.CharField(verbose_name='Phone Number', max_length=10)
    message = models.TextField(verbose_name='Message')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')

    def __str__(self):
        return self.name