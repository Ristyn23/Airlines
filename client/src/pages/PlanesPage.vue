
<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const planes = ref([]);
const planeToAdd = ref({});
const planeToEdit = ref({});

async function fetchPlanes() {
    const r = await axios.get('/api/planes/');
    planes.value = r.data;
}

async function onPlaneAdd() {
    await axios.post('/api/planes/', {
        ...planeToAdd.value,
    });
    planeToAdd.value = {};
    await fetchPlanes();
}

async function onRemoveClick(plane) {
    await axios.delete(`/api/planes/${plane.id}/`);
    await fetchPlanes();
}

async function onPlaneEditClick(plane) {
    planeToEdit.value = { ...plane };
}

async function onUpdatePlane() {
    await axios.put(`/api/planes/${planeToEdit.value.id}/`, {
        ...planeToEdit.value,
    });
    await fetchPlanes();
}

onBeforeMount(() => {
    fetchPlanes();
})
</script>

<template>
    <div class="container mt-4">
        <h2>Самолёты</h2>

        <form @submit.prevent.stop="onPlaneAdd">
            <div class="row g-2 mb-3">
                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="planeToAdd.model"
                            required
                        />
                        <label>Модель самолёта</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="planeToAdd.board_number"
                            required
                        />
                        <label>Бортовой номер</label>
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
            v-for="item in planes"
            :key="item.id"
            class="card mb-2"
        >
            <div class="card-body d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-1">{{ item.model }}</h5>
                    <div>{{ item.board_number }}</div>
                </div>

                <div class="d-flex gap-2">
                    <button
                        class="btn btn-success"
                        @click="onPlaneEditClick(item)"
                        data-bs-toggle="modal"
                        data-bs-target="#editPlaneModal"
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

        <div class="modal fade" id="editPlaneModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Редактировать самолёт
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
                                        v-model="planeToEdit.model"
                                    />
                                    <label>Модель самолёта</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="planeToEdit.board_number"
                                    />
                                    <label>Бортовой номер</label>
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
                            @click="onUpdatePlane"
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
