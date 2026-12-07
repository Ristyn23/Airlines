
<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const aeroporti = ref([]);
const aeroportToAdd = ref({});
const aeroportToEdit = ref({});

async function fetchAeroports() {
    const r = await axios.get('/api/aeroports/');
    aeroporti.value = r.data;
}

async function onAeroportAdd() {
    await axios.post('/api/aeroports/', {
        ...aeroportToAdd.value,
    });
    aeroportToAdd.value = {};
    await fetchAeroports();
}

async function onRemoveClick(aeroport) {
    await axios.delete(`/api/aeroports/${aeroport.id}/`);
    await fetchAeroports();
}

async function onAeroportEditClick(aeroport) {
    aeroportToEdit.value = { ...aeroport };
}

async function onUpdateAeroport() {
    await axios.put(`/api/aeroports/${aeroportToEdit.value.id}/`, {
        ...aeroportToEdit.value,
    });
    await fetchAeroports();
}

onBeforeMount(() => {
    fetchAeroports();
})
</script>

<template>
    <div class="container mt-4">
        <h2>Аэропорты</h2>

        <form @submit.prevent.stop="onAeroportAdd">
            <div class="row g-2 mb-3">
                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="aeroportToAdd.name"
                            required
                        />
                        <label>Название аэропорта</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="aeroportToAdd.city"
                            required
                        />
                        <label>Город</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="aeroportToAdd.country"
                            required
                        />
                        <label>Страна</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="aeroportToAdd.iata_code"
                            required
                        />
                        <label>IATA код</label>
                    </div>
                </div>

                <div class="col-auto">
                    <button class="btn btn-primary h-100">
                        Добавить
                    </button>
                </div>
            </div>
        </form>

        <div
            v-for="item in aeroporti"
            :key="item.id"
            class="card mb-2"
        >
            <div class="card-body d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-1">{{ item.name }}</h5>
                    <div>{{ item.city }}, {{ item.country }}</div>
                    <div>{{ item.iata_code }}</div>
                </div>

                <div class="d-flex gap-2">
                    <button
                        class="btn btn-success"
                        @click="onAeroportEditClick(item)"
                        data-bs-toggle="modal"
                        data-bs-target="#editAeroportModal"
                    >
                        Редактировать
                    </button>

                    <button
                        class="btn btn-danger"
                        @click="onRemoveClick(item)"
                    >
                        Удалить
                    </button>
                </div>
            </div>
        </div>

        <div class="modal fade" id="editAeroportModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Редактировать аэропорт
                        </h1>

                        <button
                            type="button"
                            class="btn-close"
                            data-bs-dismiss="modal"
                            aria-label="Close"
                        ></button>
                    </div>

                    <div class="modal-body">
                        <div class="row g-2">
                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="aeroportToEdit.name"
                                    />
                                    <label>Название аэропорта</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="aeroportToEdit.city"
                                    />
                                    <label>Город</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="aeroportToEdit.country"
                                    />
                                    <label>Страна</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="aeroportToEdit.iata_code"
                                    />
                                    <label>IATA код</label>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="modal-footer">
                        <button
                            type="button"
                            class="btn btn-secondary"
                            data-bs-dismiss="modal"
                        >
                            Закрыть
                        </button>

                        <button
                            type="button"
                            class="btn btn-primary"
                            data-bs-dismiss="modal"
                            @click="onUpdateAeroport"
                        >
                            Сохранить
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<style>
</style>
