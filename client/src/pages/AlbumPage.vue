
<script setup>
import { computed, onBeforeMount, ref } from 'vue';
import axios from 'axios';

const album = ref([]);
const aeroports = ref([]);
const pictureToView = ref({});

async function fetchAlbum() {
    const r = await axios.get('/api/aeroport_photos/');
    album.value = r.data.results;
}

async function fetchAeroports() {
    const r = await axios.get('/api/aeroports/');
    aeroports.value = r.data.results;
}

onBeforeMount(async () => {
    await fetchAlbum();
    await fetchAeroports();
});

const albumByAeroport = computed(() => {
    const map = {};

    for (const item of album.value) {
        const aeroportId = item.aeroport;

        if (map[aeroportId] === undefined) {
            map[aeroportId] = [];
        }

        map[aeroportId].push(item);
    }

    return map;
});

const aeroportsWithImages = computed(() => {
    const result = [];

    for (const aeroport of aeroports.value) {
        const images = albumByAeroport.value[aeroport.id] || [];

        if (images.length > 0) {
            result.push(aeroport);
        }
    }

    return result;
});

function onPictureClick(picture) {
    pictureToView.value = picture;
}

async function onAlbumDelete(picture) {
    await axios.delete(`/api/aeroport_photos/${picture.id}/`);
    await fetchAlbum();
}
</script>

<template>
    <div class="container mt-4">
        <h2>Альбом аэропортов</h2>

        <div v-for="aeroport in aeroportsWithImages" :key="aeroport.id" class="mb-4">
            <h5>
                {{ aeroport.name }} — {{ aeroport.city }}
            </h5>

            <div class="row g-3">
                <div
                    v-for="item in albumByAeroport[aeroport.id]"
                    :key="item.id"
                    class="col-auto"
                >
                    <div class="image-box">
                        <img
                            :src="item.image"
                            alt=""
                            style="max-height: 200px;"
                            data-bs-target="#clickPicture"
                            data-bs-toggle="modal"
                            @click="onPictureClick(item)"
                        />

                        <button
                            class="overlay-btn"
                            type="button"
                            @click="onAlbumDelete(item)"
                        >
                            Удалить
                        </button>
                    </div>
                </div>
            </div>
        </div>

        <div v-if="aeroportsWithImages.length === 0">
            Фотографий пока нет.
        </div>

        <div class="modal fade" id="clickPicture" aria-hidden="true">
            <div class="modal-dialog modal-dialog-centered">
                <div class="modal-content">
                    <div class="modal-body text-center">
                        <img
                            :src="pictureToView.image"
                            alt=""
                            class="img-fluid"
                        />
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<style scoped>
.image-box {
    position: relative;
    display: inline-block;
}

.image-box img {
    display: block;
    max-width: 100%;
    height: auto;
    cursor: pointer;
}

.overlay-btn {
    position: absolute;
    bottom: 5px;
    right: 5px;
    padding: 5px;
    background-color: rgba(220, 53, 69, 0.8);
    color: white;
    border: none;
    border-radius: 6px;
    cursor: pointer;
}
</style>
