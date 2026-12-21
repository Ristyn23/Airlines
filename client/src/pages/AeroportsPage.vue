
<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const aeroporti = ref([]);
const aeroportToAdd = ref({});
const aeroportToEdit = ref({});
const statistics = ref({});
const showStatistic = ref(false);

const aeroportPictureRef = ref();
const aeroportEditPictureRef = ref();

const aeroportAddImageUrl = ref();
const aeroportEditImageUrl = ref();
const selectedImage = ref();

const album = ref([]);
const selectedAeroport = ref(null);

const albumAddPictureRef = ref();
const albumAddImageUrl = ref();
const aeroportForAlbumAdd = ref(null);

async function fetchAeroports() {
    const r = await axios.get('/api/aeroports/');
    aeroporti.value = r.data.results;

    const stats = await axios.get('/api/aeroports/stats/');
    statistics.value = stats.data;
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

    if (aeroportAddImageUrl.value) {
        URL.revokeObjectURL(aeroportAddImageUrl.value);
    }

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

    if (aeroportEditImageUrl.value && aeroportEditImageUrl.value.startsWith('blob:')) {
        URL.revokeObjectURL(aeroportEditImageUrl.value);
    }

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

async function onAeroportImagesClick(aeroport) {
    selectedAeroport.value = aeroport;

    const r = await axios.get('/api/aeroport_photos/');

    album.value = r.data.results.filter(
        item => item.aeroport == aeroport.id
    );
}

function onAlbumModelOpen(aeroport) {
    aeroportForAlbumAdd.value = aeroport;

    if (albumAddImageUrl.value) {
        URL.revokeObjectURL(albumAddImageUrl.value);
    }

    albumAddImageUrl.value = null;

    if (albumAddPictureRef.value) {
        albumAddPictureRef.value.value = '';
    }
}

function albumAddPictureChange() {
    const file = albumAddPictureRef.value.files[0];

    if (albumAddImageUrl.value) {
        URL.revokeObjectURL(albumAddImageUrl.value);
    }

    if (file) {
        albumAddImageUrl.value = URL.createObjectURL(file);
    }
}

async function onAlbumAdd() {
    const file = albumAddPictureRef.value.files[0];

    if (!file || !aeroportForAlbumAdd.value) {
        return;
    }

    const formData = new FormData();

    formData.append('image', file);
    formData.append('aeroport', aeroportForAlbumAdd.value.id);

    await axios.post('/api/aeroport_photos/', formData);

    if (albumAddImageUrl.value) {
        URL.revokeObjectURL(albumAddImageUrl.value);
    }

    albumAddImageUrl.value = null;
    albumAddPictureRef.value.value = '';
}

onBeforeMount(() => {
    fetchAeroports();
});
</script>

<template>
    <div class="container mt-4">
        <h2>Аэропорты</h2>

        <div class="alert alert-light border mb-3">
            Количество аэропортов: {{ statistics.count }}
        </div>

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
                        class="btn btn-info"
                        data-bs-toggle="modal"
                        data-bs-target="#aeroportImages"
                        @click="onAeroportImagesClick(item)"
                    >
                        Просмотр альбома
                    </button>

                    <button
                        class="btn btn-warning"
                        @click="onAlbumModelOpen(item)"
                        data-bs-toggle="modal"
                        data-bs-target="#addAlbum"
                    >
                        Добавить фото в альбом
                    </button>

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

        <div class="modal fade" id="addAlbum" tabindex="-1">
            <div class="modal-dialog modal-dialog-centered">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Добавить фото в альбом
                        </h1>

                        <button
                            type="button"
                            class="btn-close"
                            data-bs-dismiss="modal"
                        ></button>
                    </div>

                    <div class="modal-body">
                        <input
                            type="file"
                            class="form-control"
                            ref="albumAddPictureRef"
                            accept="image/*"
                            @change="albumAddPictureChange"
                        />

                        <div class="mt-3" v-if="albumAddImageUrl">
                            <img
                                :src="albumAddImageUrl"
                                style="max-height: 150px;"
                                alt=""
                            />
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
                            @click="onAlbumAdd"
                        >
                            Сохранить
                        </button>
                    </div>
                </div>
            </div>
        </div>

        <div class="modal fade" id="aeroportImages" tabindex="-1" aria-hidden="true">
            <div class="modal-dialog modal-lg modal-dialog-centered">
                <div class="modal-content">

                    <div class="modal-header">
                        <h5 class="modal-title">
                            Альбом аэропорта {{ selectedAeroport ? selectedAeroport.name : '' }}
                        </h5>

                        <button
                            type="button"
                            class="btn-close"
                            data-bs-dismiss="modal"
                            aria-label="Закрыть"
                        ></button>
                    </div>

                    <div class="modal-body">
                        <div v-if="album.length === 0" class="text-center">
                            В альбоме пока нет фотографий
                        </div>

                        <div
                            v-else
                            id="carouselAeroport"
                            class="carousel carousel-dark slide"
                            data-bs-ride="carousel"
                        >
                            <div class="carousel-inner">
                                <div
                                    class="carousel-item"
                                    :class="{ active: index == 0 }"
                                    v-for="(image, index) in album"
                                    :key="image.id"
                                >
                                    <img
                                        :src="image.image"
                                        class="carousel-image"
                                    />
                                </div>
                            </div>

                            <button
                                class="carousel-control-prev"
                                type="button"
                                data-bs-target="#carouselAeroport"
                                data-bs-slide="prev"
                            >
                                <span class="carousel-control-prev-icon" aria-hidden="true"></span>
                                <span class="visually-hidden">Предыдущий</span>
                            </button>

                            <button
                                class="carousel-control-next"
                                type="button"
                                data-bs-target="#carouselAeroport"
                                data-bs-slide="next"
                            >
                                <span class="carousel-control-next-icon" aria-hidden="true"></span>
                                <span class="visually-hidden">Следующий</span>
                            </button>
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
.carousel-image {
    width: 100%;
    height: 450px;
    object-fit: contain;
    object-position: center;
    margin: 0 auto;
}
</style>
