from django.apps import AppConfig


class HmsAppConfig(AppConfig):
    name = 'hms_app'
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.apps import AppConfig

class HmsAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'hms_app'

