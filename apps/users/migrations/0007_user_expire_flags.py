from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0006_user_ukey_sn'),
    ]

    operations = [
        migrations.AddField(
            model_name='user',
            name='expire_account',
            field=models.BooleanField(default=True, verbose_name='Account expires'),
        ),
        migrations.AddField(
            model_name='user',
            name='expire_password',
            field=models.BooleanField(default=True, verbose_name='Password expires'),
        ),
    ]
