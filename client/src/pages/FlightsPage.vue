
<script setup>
import { onBeforeMount, ref, computed, watch } from 'vue';
import axios from 'axios';

import useProfileStore from '@/stores/profileStore';

const profileStore = useProfileStore();

const flights = ref([]);
const statistics = ref({});
const filters = ref({ number: '', depature_aeroport: '', arrival_aeroport: '', plane: '', depature_date: '', arrival_date: '', depature_time: '', arrival_time: '', price: '' });
const aeroports = ref([]);
const planes = ref([]);
const flightToAdd = ref({});
const flightToEdit = ref({});

const page = ref(1);
const pageItemsCount = ref(10);
const totalCount = ref(0);
const loading = ref(false);

async function fetchFlights() {
    loading.value = true;
    const params = {
        ...filters.value,
        page: page.value,
    };

    let r = await axios.get('/api/flights/', { params });
    flights.value = r.data.results;
    totalCount.value = r.data.count;

    const stats = await axios.get('/api/flights/stats/', { params });
    statistics.value = stats.data;
    loading.value = false;
}

const pagesCount = computed(() => {
    return Math.ceil(totalCount.value / pageItemsCount.value);
});

const flightsFiltered = computed(() => {
    return flights.value;
});

watch(page, () => {
    fetchFlights();
});

function dropFilters() {
    filters.value = { number: '', depature_aeroport: '', arrival_aeroport: '', plane: '', depature_date: '', arrival_date: '', depature_time: '', arrival_time: '', price: '' };
    page.value = 1;
    fetchFlights();
}

async function fetchAeroports() {
    const r = await axios.get('/api/aeroports/');
    aeroports.value = r.data.results;
}

async function fetchPlanes() {
    const r = await axios.get('/api/planes/');
    planes.value = r.data.results;
}

async function onFlightAdd() {
    await axios.post('/api/flights/', {
        ...flightToAdd.value,
    });
    flightToAdd.value = {};
    await fetchFlights();
}

async function onRemoveClick(flight) {
    await axios.delete(`/api/flights/${flight.id}/`);
    await fetchFlights();
}

async function onFlightEditClick(flight) {
    flightToEdit.value = { ...flight };
}

async function onUpdateFlight() {
    await axios.put(`/api/flights/${flightToEdit.value.id}/`, {
        ...flightToEdit.value,
    });
    await fetchFlights();
}

onBeforeMount(() => {
    fetchFlights();
    fetchAeroports();
    fetchPlanes();
})
</script>

<template>
    <div class="container mt-4">
        <h2>Рейсы</h2>

        <div class="alert alert-light border mb-3">
            <div>Количество рейсов: {{ statistics.count }}</div>
            <div v-if="statistics.count > 0">
                Средняя цена: {{ statistics.avg_price?.toFixed(2) }}
                Минимальная цена: {{ statistics.min_price?.toFixed(2) }}
                Максимальная цена: {{ statistics.max_price?.toFixed(2) }}
            </div>
        </div>

        <div class="row g-2 mb-3">
            <div class="col"><input type="text" class="form-control" placeholder="Номер рейса" v-model="filters.number" @input="fetchFlights" /></div>
            <div class="col"><select class="form-select" v-model="filters.depature_aeroport" @change="fetchFlights"><option value="">Аэропорт отправления</option><option v-for="item in aeroports" :key="item.id" :value="item.id">{{ item.name }}</option></select></div>
            <div class="col"><select class="form-select" v-model="filters.arrival_aeroport" @change="fetchFlights"><option value="">Аэропорт прибытия</option><option v-for="item in aeroports" :key="item.id" :value="item.id">{{ item.name }}</option></select></div>
            <div class="col"><select class="form-select" v-model="filters.plane" @change="fetchFlights"><option value="">Самолёт</option><option v-for="item in planes" :key="item.id" :value="item.id">{{ item.model }} ({{ item.board_number }})</option></select></div>
            <div class="col"><input type="date" class="form-control" title="Дата вылета" v-model="filters.depature_date" @change="fetchFlights" /></div>
            <div class="col"><input type="date" class="form-control" title="Дата прибытия" v-model="filters.arrival_date" @change="fetchFlights" /></div>
            <div class="col"><input type="time" class="form-control" title="Время вылета" v-model="filters.depature_time" @change="fetchFlights" /></div>
            <div class="col"><input type="time" class="form-control" title="Время прибытия" v-model="filters.arrival_time" @change="fetchFlights" /></div>
            <div class="col"><input type="number" step="0.01" class="form-control" placeholder="Цена" v-model="filters.price" @input="fetchFlights" /></div>
            <div class="col-auto"><button type="button" class="btn btn-secondary h-100" @click="dropFilters">Сбросить фильтры</button></div>
        </div>

        <form v-if="profileStore.isSuperuser" @submit.prevent.stop="onFlightAdd">
            <div class="row g-2 mb-2">
                <div class="col">
                    <div class="form-floating">
                        <input type="text" class="form-control" v-model="flightToAdd.number" required />
                        <label>Номер рейса</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input type="date" class="form-control" v-model="flightToAdd.depature_date" required />
                        <label>Дата вылета</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input type="time" class="form-control" v-model="flightToAdd.depature_time" required />
                        <label>Время вылета</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input type="date" class="form-control" v-model="flightToAdd.arrival_date" required />
                        <label>Дата прибытия</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input type="time" class="form-control" v-model="flightToAdd.arrival_time" required />
                        <label>Время прибытия</label>
                    </div>
                </div>
            </div>

            <div class="row g-2 mb-3">
                <div class="col">
                    <div class="form-floating">
                        <select class="form-select" v-model="flightToAdd.depature_aeroport" required>
                            <option :value="item.id" v-for="item in aeroports" :key="item.id">
                                {{ item.name }}
                            </option>
                        </select>
                        <label>Аэропорт отправления</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <select class="form-select" v-model="flightToAdd.arrival_aeroport" required>
                            <option :value="item.id" v-for="item in aeroports" :key="item.id">
                                {{ item.name }}
                            </option>
                        </select>
                        <label>Аэропорт прибытия</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <select class="form-select" v-model="flightToAdd.plane" required>
                            <option :value="item.id" v-for="item in planes" :key="item.id">
                                {{ item.model }} ({{ item.board_number }})
                            </option>
                        </select>
                        <label>Самолёт</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input type="number" step="0.01" min="0" class="form-control" v-model="flightToAdd.price" required />
                        <label>Стоимость</label>
                    </div>
                </div>

                <div class="col">
                    <button class="btn btn-primary w-100 h-100" type="submit">
                        Добавить
                    </button>
                </div>
            </div>
        </form>

        <div v-for="item in flightsFiltered" :key="item.id" class="card mb-2">
            <div class="card-body d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-1">Рейс {{ item.number }}</h5>
                    <div>Вылет (UTC +8): {{ item.depature_date }} {{ item.depature_time }}</div>
                    <div>Прибытие (UTC +8): {{ item.arrival_date }} {{ item.arrival_time }}</div>
                    <div>Аэропорт отправления: {{ item.departure_airport.name }}</div>
                    <div>Аэропорт прибытия: {{ item.arrival_airport.name }}</div>
                    <div>Самолёт: {{ item.plane_instance.model }}</div>
                    <div>Стоимость: {{ item.price }}</div>
                </div>

                <div v-if="profileStore.isSuperuser" class="d-flex gap-2">
                    <button  class="btn btn-success" @click="onFlightEditClick(item)" data-bs-toggle="modal" data-bs-target="#editFlightModal">
                        <i class="bi bi-pencil"></i>
                    </button>

                    <button class="btn btn-danger" @click="onRemoveClick(item)">
                        <i class="bi bi-trash-fill"></i>
                    </button>
                </div>
            </div>
        </div>

        <nav aria-label="Page navigation example">
    <ul class="pagination justify-content-center">

        <li class="page-item disabled" v-if="page <= 1">
            <a class="page-link" href="#"><<</a>
        </li>
        <li class="page-item" @click="page = 1" v-if="page !== 1">
            <a class="page-link" href="#"><<</a>
        </li>

        <li class="page-item disabled" v-if="page <= 1">
            <a class="page-link" href="#"><</a>
        </li>
        <li class="page-item" @click="page -= 1" v-if="page !== 1">
            <a class="page-link" href="#"><</a>
        </li>

        <li @click="page = page - 1" class="page-item" v-if="page - 1 > 0">
            <a class="page-link">{{ page - 1 }}</a>
        </li>
        <li class="page-item active" v-if="page > 0">
            <span class="page-link">{{ page }}</span>
        </li>
        <li @click="page = page + 1" class="page-item" v-if="page + 1 < pagesCount">
            <a class="page-link">{{ page + 1 }}</a>
        </li>
        <li @click="page = page + 2" class="page-item" v-if="page + 2 < pagesCount">
            <a class="page-link">{{ page + 2 }}</a>
        </li>

        <li class="page-item">
            <a class="page-link" href="#" @click="page += 1" v-if="page !== pagesCount-1">
                >
            </a>
        </li>
        <li class="page-item disabled" v-if="page === pagesCount-1">
            <a class="page-link" href="#">></a>
        </li>

        <li class="page-item">
            <a class="page-link" href="#" @click="page = pagesCount-1" v-if="page !== pagesCount-1">>></a>
        </li>
        <li class="page-item disabled" v-if="page === pagesCount-1">
            <a class="page-link" href="#">>></a>
        </li>

    </ul>
</nav>

        <div class="modal fade" id="editFlightModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Редактировать рейс
                        </h1>

                        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                    </div>

                    <div class="modal-body">
                        <div class="row g-2">
                            <div class="col-12">
                                <div class="form-floating">
                                    <input type="text" class="form-control" v-model="flightToEdit.number" />
                                    <label>Номер рейса</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input type="date" class="form-control" v-model="flightToEdit.depature_date" />
                                    <label>Дата вылета</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input type="time" class="form-control" v-model="flightToEdit.depature_time" />
                                    <label>Время вылета</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input type="date" class="form-control" v-model="flightToEdit.arrival_date" />
                                    <label>Дата прибытия</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input type="time" class="form-control" v-model="flightToEdit.arrival_time" />
                                    <label>Время прибытия</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <select class="form-select" v-model="flightToEdit.depature_aeroport">
                                        <option :value="item.id" v-for="item in aeroports" :key="item.id">
                                            {{ item.name }}
                                        </option>
                                    </select>
                                    <label>Аэропорт отправления</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <select class="form-select" v-model="flightToEdit.arrival_aeroport">
                                        <option :value="item.id" v-for="item in aeroports" :key="item.id">
                                            {{ item.name }}
                                        </option>
                                    </select>
                                    <label>Аэропорт прибытия</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <select class="form-select" v-model="flightToEdit.plane">
                                        <option :value="item.id" v-for="item in planes" :key="item.id">
                                            {{ item.model }} ({{ item.board_number }})
                                        </option>
                                    </select>
                                    <label>Самолёт</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input type="float" class="form-control" v-model="flightToEdit.price" required />
                                    <option :value="item.id" v-for="item in planes" :key="item.id">
                                        {{ item.price }}
                                    </option>

                                    <label>Стоим.</label>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="modal-footer">
                        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">
                            Закрыть
                        </button>

                        <button type="button" class="btn btn-primary" data-bs-dismiss="modal" @click="onUpdateFlight">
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
