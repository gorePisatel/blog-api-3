from django.db.models import CharField

from apps.abstracts.models import AbstractSoftDeleteModel


class Group(AbstractSoftDeleteModel):
    NAME_MAX_LEN = 150
    name = CharField(
        max_length=NAME_MAX_LEN,
        unique=True,
        verbose_name='Name of the group',
    )

    class Meta:
        '''Meta class for the Group model.'''

        verbose_name = 'Group'
        verbose_name_plural = 'Groups'

    def __str__(self) -> str:
        '''String representation of the Group model.'''

        return self.name