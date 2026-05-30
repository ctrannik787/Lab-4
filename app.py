{% extends "base.html" %}

{% block title %}Просмотр пользователя{% endblock %}

{% block content %}
    <section class="panel">
        <div class="panel-head">
            <div>
                <h1>Карточка пользователя</h1>
                <p>Детальная информация об учётной записи.</p>
            </div>
            <a class="button ghost" href="{{ url_for('index') }}">Назад</a>
        </div>

        <table class="detail-table">
            <tbody>
                <tr>
                    <th>Идентификатор</th>
                    <td>{{ user.id }}</td>
                </tr>
                <tr>
                    <th>Логин</th>
                    <td>{{ user.login }}</td>
                </tr>
                <tr>
                    <th>Фамилия</th>
                    <td>{{ user.last_name or '—' }}</td>
                </tr>
                <tr>
                    <th>Имя</th>
                    <td>{{ user.first_name }}</td>
                </tr>
                <tr>
                    <th>Отчество</th>
                    <td>{{ user.middle_name or '—' }}</td>
                </tr>
                <tr>
                    <th>Роль</th>
                    <td>{{ user.role_name or 'Без роли' }}</td>
                </tr>
            </tbody>
        </table>
    </section>
{% endblock %}
