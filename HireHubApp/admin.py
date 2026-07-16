from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(Country)
class ShowCountry(admin.ModelAdmin):
    list_display = ('country',)

@admin.register(State)
class ShowState(admin.ModelAdmin):
    list_display = ('country','state')

@admin.register(City)
class ShowState(admin.ModelAdmin):
    list_display = ('state','city')

@admin.register(User)
class ShowUser(admin.ModelAdmin):
    list_display = ('first_name','last_name','email','password',
                    'profile_image','ProfileImages','role','date_joined','timestamp')

@admin.register(FreelancerProfile)
class ShowFreelancerProfile(admin.ModelAdmin):
    list_display = ('user','skills','experience','hourly_rate',
                    'portfolio_link','bio','phone_number','address',
                    'country','state','city','timestamp')

@admin.register(JobCategory)
class ShowFreelancerProfile(admin.ModelAdmin):
    list_display = ('job_name','description',)

@admin.register(Project)
class ShowProject(admin.ModelAdmin):
    list_display = ('client','category','title','description',
                    'budget','dead_line','skills_required','status',
                    'timestamp',)

@admin.register(Proposal)
class ShowProposal(admin.ModelAdmin):
    list_display = ('project', 'free_lancer','proposal_text','bid_amount',
                    'delivery_days','status','timestamp',)

@admin.register(Hire)
class ShowHire(admin.ModelAdmin):
    list_display = ('project','free_lancer','hiredDate','status',)

@admin.register(Payment)
class ShowPayment(admin.ModelAdmin):
    list_display = ('user','project','amount','payment_method',
                    'status','payment_date','timestamp',)

@admin.register(Review)
class ShowReview(admin.ModelAdmin):
    list_display = ('project','client','free_lancer','rating',
                    'comment','timestamp',)

@admin.register(Message)
class ShowMessage(admin.ModelAdmin):
    list_display = ('sender','receiver','message','timestamp',)

@admin.register(ContactUs)
class ShowContactUs(admin.ModelAdmin):
    list_display = ('name','email','phone_number','message','timestamp')