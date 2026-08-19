from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("forum_permission", "0005_userforumpermission_authenticated_user")]

    operations = [
        migrations.AlterField(
            model_name=model_name,
            name="id",
            field=models.BigAutoField(
                auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
            ),
        )
        for model_name in (
            "forumpermission",
            "groupforumpermission",
            "userforumpermission",
        )
    ]
