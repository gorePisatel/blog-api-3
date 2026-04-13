from typing import Any

from django.db.models import Model, DateTimeField, QuerySet
from django.utils import timezone as django_timezone


class AbstractBaseModel(Model):
    '''An abstract base model that provides created_at and updated_at fields.'''

    created_at = DateTimeField(
        auto_now_add=True,
        verbose_name='Date and time when the record was created',
    )
    updated_at = DateTimeField(
        auto_now=True,
        verbose_name='Date and time when the record was last updated',
    )

    class Meta:
        '''Abstract base model that provides created_at and updated_at fields.'''

        abstract = True


class AbstractSoftDeleteQuerySet(QuerySet):
    '''Custom queryset for soft delete models.'''

    def get_deleted(self) -> QuerySet['AbstractSoftDeleteModel']:
        '''Returns a queryset of soft deleted records.'''

        return self.filter(deleted_at__isnull=False)
    
    def get_not_deleted(self) -> QuerySet['AbstractSoftDeleteModel']:
        '''Returns a queryset of not soft deleted records.'''

        return self.filter(deleted_at__isnull=True)
    ...


class AbstractSoftDeleteModel(AbstractBaseModel):

    deleted_at = DateTimeField(
        null=True,
        blank=True,
        verbose_name='Date and time when the record was soft deleted',
    )

    objects: AbstractSoftDeleteQuerySet = AbstractSoftDeleteQuerySet.as_manager()

    class Meta:
        '''Abstract base model that provides created_at, updated_at and deleted_at fields.'''

        abstract = True

    def delete(self, *args: tuple[Any, ...], **kwargs: dict[Any, Any]) -> None:
        '''Soft delete the record by setting the deleted_at field to the current date and time.'''

        self.deleted_at = django_timezone.now()
        self.save(update_fields=['deleted_at'])

    def hard_delete(self, *args: tuple[Any, ...], **kwargs: dict[Any, Any]) -> None:
        '''Permanently delete the record from the database.'''

        super().delete(*args, **kwargs)

    def is_deleted(self) -> bool:
        '''Returns True if the record is soft deleted, False otherwise.'''

        return True if self.deleted_at else False
    