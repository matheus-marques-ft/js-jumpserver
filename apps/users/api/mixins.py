# -*- coding: utf-8 -*-
#
from orgs.utils import current_org
from users.models import User


class UserQuerysetMixin:
    def get_queryset(self):
        # Inclui contas de serviço (get_members() do org raiz as oculta)
        queryset = User.objects.all()
        if not current_org.is_root():
            queryset = current_org.get_members()
        return queryset


class EditableUserQuerysetMixin(UserQuerysetMixin):
    """Para APIs que alteram o usuário: contas de sistema ficam de fora (404)."""

    def get_queryset(self):
        return User.exclude_system_accounts(super().get_queryset())
