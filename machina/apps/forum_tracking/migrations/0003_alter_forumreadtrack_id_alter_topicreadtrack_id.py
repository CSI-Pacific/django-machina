from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("forum_tracking", "0002_auto_20160607_0502")]

    operations = [
        migrations.AlterField(
            model_name=model_name,
            name="id",
            field=models.BigAutoField(
                auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
            ),
        )
        for model_name in ("forumreadtrack", "topicreadtrack")
    ]
