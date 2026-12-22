<script setup>
import useProfileStore from '@/stores/profileStore';
import { storeToRefs } from 'pinia';

const profileStore = useProfileStore();

const {
    isAuthenticated,
    userName
} = storeToRefs(profileStore);

async function onLogoutButtonClick() {
    profileStore.logout();
}

async function onLoginButtonClick() {
    window.location.href = '/login';
}
</script>

<template>
    <nav class="navbar navbar-expand-sm bg-body-tertiary">
        <div class="container-fluid">
            <a class="navbar-brand" href="#">
                <i class="bi bi-airplane-fill"></i>
                Авиабилеты
            </a>

            <button
                class="navbar-toggler"
                type="button"
                data-bs-toggle="collapse"
                data-bs-target="#navbarNav"
                aria-controls="navbarNav"
                aria-expanded="false"
                aria-label="Toggle navigation"
            >
                <span class="navbar-toggler-icon"></span>
            </button>

            <div
                class="collapse navbar-collapse w-100 justify-content-between"
                id="navbarNav"
            >
                <ul class="navbar-nav">
                    <li class="nav-item">
                        <router-link class="nav-link" to="/">
                            Home
                        </router-link>
                    </li>

                    <li class="nav-item">
                        <router-link class="nav-link" to="/clients">
                            Клиенты
                        </router-link>
                    </li>

                    <li class="nav-item">
                        <router-link
                            class="nav-link"
                            to="/planes"
                            v-if="profileStore.isSuperuser"
                        >
                            Самолёты
                        </router-link>
                    </li>

                    <li
                        class="nav-item"
                        v-if="profileStore.isSuperuser"
                    >
                        <router-link class="nav-link" to="/seats">
                            Места
                        </router-link>
                    </li>

                    <li class="nav-item">
                        <router-link class="nav-link" to="/tickets">
                            Билеты
                        </router-link>
                    </li>

                    <li class="nav-item">
                        <router-link class="nav-link" to="/flights">
                            Рейсы
                        </router-link>
                    </li>

                    <li class="nav-item">
                        <router-link class="nav-link" to="/aeroports">
                            Аэропорты
                        </router-link>
                    </li>

                    <li
                        class="nav-item"
                        v-if="isAuthenticated"
                    >
                        <router-link class="nav-link" to="/totp">
                            TOTP
                        </router-link>
                    </li>
                </ul>

                <ul class="navbar-nav">
                    <li class="nav-item dropdown">
                        <a v-if="isAuthenticated">
                            Авторизован:
                        </a>

                        <a
                            class="nav-link-dropdown-toggle"
                            href="#"
                            role="button"
                            data-bs-toggle="dropdown"
                            aria-expanded="false"
                        >
                            {{ userName }}
                        </a>

                        <ul class="dropdown-menu">
                            <li>
                                <a class="dropdown-item" href="/admin">
                                    Админка
                                </a>
                            </li>
                        </ul>
                    </li>

                    <li class="nav-item">
                        <div>
                            <button
                                v-if="isAuthenticated"
                                class="btn btn-outline-success"
                                @click="onLogoutButtonClick"
                            >
                                Выход
                            </button>

                            <button
                                v-if="!isAuthenticated"
                                class="btn btn-outline-success"
                                @click="onLoginButtonClick"
                            >
                                Войти
                            </button>
                        </div>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</template>