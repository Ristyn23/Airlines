<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const planes = ref([]);
const statistics = ref({});
const planeToAdd = ref({});
const planeToEdit = ref({});

const planePictureRef = ref();
const planeEditPictureRef = ref();

const planeAddImageUrl = ref();
const planeEditImageUrl = ref();
const selectedImage = ref();

async function fetchPlanes() {
    const r = await axios.get('/api/planes/');
    planes.value = r.data.results;
    const stats = await axios.get('/api/planes/stats/');
    statistics.value = stats.data;
}

async function onPlaneAdd() {
    const formData = new FormData();

    if (planePictureRef.value.files.length > 0) {
        formData.append('image', planePictureRef.value.files[0]);
    }

    formData.set('model', planeToAdd.value.model);
    formData.set('board_number', planeToAdd.value.board_number);

    await axios.post('/api/planes/', formData, {
        headers: {
            'Content-Type': 'multipart/form-data'
        }
    });

    planeToAdd.value = {};
    planePictureRef.value.value = '';
    planeAddImageUrl.value = null;

    await fetchPlanes();
}

function planeAddPictureChange() {
    const file = planePictureRef.value.files[0];

    if (file) {
        planeAddImageUrl.value = URL.createObjectURL(file);
    }
}

async function onRemoveClick(plane) {
    await axios.delete(`/api/planes/${plane.id}/`);
    await fetchPlanes();
}

async function onPlaneEditClick(plane) {
    planeToEdit.value = { ...plane };
    planeEditImageUrl.value = plane.image;
    planeEditPictureRef.value.value = '';
}

function planeEditPictureChange() {
    const file = planeEditPictureRef.value.files[0];

    if (file) {
        planeEditImageUrl.value = URL.createObjectURL(file);
    }
}

async function onUpdatePlane() {
    const formData = new FormData();

    formData.set('model', planeToEdit.value.model);
    formData.set('board_number', planeToEdit.value.board_number);

    if (planeEditPictureRef.value.files.length > 0) {
        formData.append('image', planeEditPictureRef.value.files[0]);
    }

    await axios.patch(`/api/planes/${planeToEdit.value.id}/`, formData, {
        headers: {
            'Content-Type': 'multipart/form-data'
        }
    });

    await fetchPlanes();
}

function onImageClick(image) {
    selectedImage.value = image;
}

onBeforeMount(() => {
    fetchPlanes();
})
</script>

<template>
    <div class="container mt-4">
        <h2>Самолёты</h2>

        <div class="alert alert-light border mb-3">
            Количество самолётов: {{ statistics.count }}
        </div>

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
                    <input
                        class="form-control"
                        type="file"
                        ref="planePictureRef"
                        accept="image/*"
                        @change="planeAddPictureChange"
                    />
                </div>

                <div class="col-auto" v-if="planeAddImageUrl">
                    <img
                        :src="planeAddImageUrl"
                        style="max-height: 60px;"
                        alt=""
                    />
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

                    <div v-if="item.image">
                        <img
                            :src="item.image"
                            style="max-height: 100px; cursor: pointer;"
                            alt=""
                            @click="onImageClick(item.image)"
                            data-bs-toggle="modal"
                            data-bs-target="#planeImageModal"
                        />
                    </div>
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

                            <div class="col-12">
                                <label class="form-label">Изображение</label>
                                <input
                                    class="form-control"
                                    type="file"
                                    ref="planeEditPictureRef"
                                    accept="image/*"
                                    @change="planeEditPictureChange"
                                />
                            </div>

                            <div class="col-12" v-if="planeEditImageUrl">
                                <img
                                    :src="planeEditImageUrl"
                                    style="max-height: 100px;"
                                    alt=""
                                />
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

        <div class="modal fade" id="planeImageModal" tabindex="-1">
            <div class="modal-dialog modal-lg modal-dialog-centered">
                <div class="modal-content">
                    <div class="modal-body text-center">
                        <img
                            :src="selectedImage"
                            class="img-fluid"
                            alt=""
                        />
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<style>
</style>