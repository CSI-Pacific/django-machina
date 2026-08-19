from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("forum_polls", "0003_topicpoll_hide_results")]

    operations = [
        migrations.AlterField(
            model_name=model_name,
            name="id",
            field=models.BigAutoField(
                auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
            ),
        )
        for model_name in ("topicpoll", "topicpolloption", "topicpollvote")
    ]
