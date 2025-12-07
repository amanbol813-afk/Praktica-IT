from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import (StudyRequest,JobRequest,ContactInfo,Post,Certificate,Student,Rabota)
from .BOT.telegram_utils import send_telegram_message


@receiver(post_save, sender=StudyRequest)
def notify_study_request(sender, instance, created, **kwargs):
    if created:
        text = (
            f"Новая заявка на обучение\n"
            f"Имя: {instance.full_name}\n"
            f"Телефон: {instance.phone}\n"
            f"Email: {instance.email}"
        )
        send_telegram_message(text)

@receiver(post_save, sender=JobRequest)
def notify_job_request(sender, instance, created, **kwargs):
    if created:
        text = (
            f"Новая заявка на работу\n"
            f"Имя: {instance.full_name}\n"
            f"Телефон: {instance.phone}\n"
            f"Email: {instance.email}\n"
            f"Должность: {instance.position}\n"
            f"ЗП: {instance.salary_expectation}"
        )
        send_telegram_message(text)

@receiver(post_save, sender=ContactInfo)
def notify_contact_info(sender, instance, created, **kwargs):
    if created:
        text = (
            f"Новый контакт\n"
            f"Email: {instance.email}\n"
            f"Соцсети: {instance.social}\n"
            f"Телефон: {instance.phone}\n"
            f"Адрес: {instance.address}"
        )
        send_telegram_message(text)


@receiver(post_save, sender=Post)
def notify_post(sender, instance, created, **kwargs):
    if created:
        send_telegram_message(f"Добавлен новый пост: {instance.title}")

@receiver(post_save, sender=Certificate)
def notify_certificate(sender, instance, created, **kwargs):
    if created:
        send_telegram_message(f"Добавлен новый сертификат: {instance.title}")

@receiver(post_save, sender=Student)
def notify_student(sender, instance, created, **kwargs):
    if created:
        send_telegram_message(f"Добавлен новый студент: {instance.first_name} {instance.last_name}")

@receiver(post_save, sender=Rabota)
def notify_rabota(sender, instance, created, **kwargs):
    if created:
        send_telegram_message(f"Добавлен новый работник: {instance.first_name} {instance.last_name}")
