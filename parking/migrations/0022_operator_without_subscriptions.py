from django.db import migrations

OPERATOR_GROUP = "Operador"


def revoke_from_operators(apps, schema_editor):
    """El rol «Operador» ya no ve el módulo de suscripciones; lo administra el dueño."""
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    permissions = Permission.objects.filter(content_type__app_label="parking", codename="view_platepolicy")
    for group in Group.objects.filter(name=OPERATOR_GROUP):
        group.permissions.remove(*permissions)


class Migration(migrations.Migration):

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
        ('contenttypes', '0002_remove_content_type_name'),
        ('parking', '0021_entry_created_by'),
    ]

    operations = [
        migrations.RunPython(revoke_from_operators, migrations.RunPython.noop),
    ]
