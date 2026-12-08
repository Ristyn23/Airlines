
<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const aeroporti = ref([]);
const aeroportToAdd = ref({});
const aeroportToEdit = ref({});

const aeroportPictureRef = ref();
const aeroportEditPictureRef = ref();

const aeroportAddImageUrl = ref();
const aeroportEditImageUrl = ref();
const selectedImage = ref();

async function fetchAeroports() {
    const r = await axios.get('/api/aeroports/');
    aeroporti.value = r.data.results;
}

async function onAeroportAdd() {
    const formData = new FormData();

    if (aeroportPictureRef.value.files.length > 0) {
        formData.append('image', aeroportPictureRef.value.files[0]);
    }

    formData.set('name', aeroportToAdd.value.name);
    formData.set('city', aeroportToAdd.value.city);
    formData.set('country', aeroportToAdd.value.country);
    formData.set('iata_code', aeroportToAdd.value.iata_code);

    await axios.post('/api/aeroports/', formData, {
        headers: {
            'Content-Type': 'multipart/form-data'
        }
    });

    aeroportToAdd.value = {};
    aeroportPictureRef.value.value = '';
    aeroportAddImageUrl.value = null;

    await fetchAeroports();
}

function aeroportAddPictureChange() {
    const file = aeroportPictureRef.value.files[0];

    if (file) {
        aeroportAddImageUrl.value = URL.createObjectURL(file);
    }
}

async function onRemoveClick(aeroport) {
    await axios.delete(`/api/aeroports/${aeroport.id}/`);
    await fetchAeroports();
}

async function onAeroportEditClick(aeroport) {
    aeroportToEdit.value = { ...aeroport };
    aeroportEditImageUrl.value = aeroport.image;
    aeroportEditPictureRef.value.value = '';
}

function aeroportEditPictureChange() {
    const file = aeroportEditPictureRef.value.files[0];

    if (file) {
        aeroportEditImageUrl.value = URL.createObjectURL(file);
    }
}

async function onUpdateAeroport() {
    const formData = new FormData();

    formData.set('name', aeroportToEdit.value.name);
    formData.set('city', aeroportToEdit.value.city);
    formData.set('country', aeroportToEdit.value.country);
    formData.set('iata_code', aeroportToEdit.value.iata_code);

    if (aeroportEditPictureRef.value.files.length > 0) {
        formData.append('image', aeroportEditPictureRef.value.files[0]);
    }

    await axios.patch(`/api/aeroports/${aeroportToEdit.value.id}/`, formData, {
        headers: {
            'Content-Type': 'multipart/form-data'
        }
    });

    await fetchAeroports();
}

function onImageClick(image) {
    selectedImage.value = image;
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
                    <input
                        class="form-control"
                        type="file"
                        ref="aeroportPictureRef"
                        accept="image/*"
                        @change="aeroportAddPictureChange"
                    />
                </div>

                <div class="col-auto" v-if="aeroportAddImageUrl">
                    <img
                        :src="aeroportAddImageUrl"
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
            v-for="item in aeroporti"
            :key="item.id"
            class="card mb-2"
        >
            <div class="card-body d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-1">{{ item.name }}</h5>
                    <div>{{ item.city }}, {{ item.country }}</div>
                    <div>{{ item.iata_code }}</div>

                    <div v-if="item.image">
                        <img
                            :src="item.image"
                            style="max-height: 100px; cursor: pointer;"
                            alt=""
                            @click="onImageClick(item.image)"
                            data-bs-toggle="modal"
                            data-bs-target="#imageModal"
                        />
                    </div>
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

                            <div class="col-12">
                                <label class="form-label">Изображение</label>
                                <input
                                    class="form-control"
                                    type="file"
                                    ref="aeroportEditPictureRef"
                                    accept="image/*"
                                    @change="aeroportEditPictureChange"
                                />
                            </div>

                            <div class="col-12" v-if="aeroportEditImageUrl">
                                <img
                                    :src="aeroportEditImageUrl"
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
                            @click="onUpdateAeroport"
                        >
                            Сохранить
                        </button>
                    </div>
                </div>
            </div>
        </div>

        <div class="modal fade" id="imageModal" tabindex="-1">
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
