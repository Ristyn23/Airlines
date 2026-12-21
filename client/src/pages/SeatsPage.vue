<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const seats = ref([]);
const statistics = ref({});
const planes = ref([]);
const seatToAdd = ref({});
const seatToEdit = ref({});

async function fetchSeats() {
    const r = await axios.get('/api/seats/');
    seats.value = r.data.results;
    const stats = await axios.get('/api/seats/stats/');
    statistics.value = stats.data;
}

async function fetchPlanes() {
    const r = await axios.get('/api/planes/');
    planes.value = r.data.results;
}

async function onSeatAdd() {
    await axios.post('/api/seats/', {
        ...seatToAdd.value,
    });
    seatToAdd.value = {};
    await fetchSeats();
}

async function onRemoveClick(seat) {
    await axios.delete(`/api/seats/${seat.id}/`);
    await fetchSeats();
}

async function onSeatEditClick(seat) {
    seatToEdit.value = { ...seat };
}

async function onUpdateSeat() {
    await axios.put(`/api/seats/${seatToEdit.value.id}/`, {
        ...seatToEdit.value,
    });
    await fetchSeats();
}

onBeforeMount(() => {
    fetchSeats();
    fetchPlanes();
})
</script>

<template>
    <div class="container mt-4">
        <h2>Места</h2>

        <div class="alert alert-light border mb-3">
            <div>Количество мест: {{ statistics.count }}</div>
            <div v-if="statistics.count > 0">
                Средний номер ряда: {{ statistics.avg_row?.toFixed(1) }}
                Минимальный номер ряда: {{ statistics.min_row }}
                Максимальный номер ряда: {{ statistics.max_row }}
            </div>
        </div>

        <form @submit.prevent.stop="onSeatAdd">
            <div class="row g-2 mb-3">
                <div class="col">
                    <div class="form-floating">
                        <select
                            class="form-select"
                            v-model="seatToAdd.plane"
                            required
                        >
                            <option
                                :value="item.id"
                                v-for="item in planes"
                                :key="item.id"
                            >
                                {{ item.model }} ({{ item.board_number }})
                            </option>
                        </select>
                        <label>Самолёт</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="number"
                            class="form-control"
                            v-model="seatToAdd.row_number"
                            required
                        />
                        <label>Номер ряда</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="text"
                            class="form-control"
                            v-model="seatToAdd.seat_letter"
                            required
                        />
                        <label>Буква места</label>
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
            v-for="item in seats"
            :key="item.id"
            class="card mb-2"
        >
            <div class="card-body d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-1">Место {{ item.row_number }}{{ item.seat_letter }}</h5>
                    <div>Самолёт: {{ item.plane }}</div>
                </div>

                <div class="d-flex gap-2">
                    <button
                        class="btn btn-success"
                        @click="onSeatEditClick(item)"
                        data-bs-toggle="modal"
                        data-bs-target="#editSeatModal"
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

        <div class="modal fade" id="editSeatModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Редактировать место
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
                                    <select
                                        class="form-select"
                                        v-model="seatToEdit.plane"
                                    >
                                        <option
                                            :value="item.id"
                                            v-for="item in planes"
                                            :key="item.id"
                                        >
                                            {{ item.model }} ({{ item.board_number }})
                                        </option>
                                    </select>
                                    <label>Самолёт</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="number"
                                        class="form-control"
                                        v-model="seatToEdit.row_number"
                                    />
                                    <label>Номер ряда</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="text"
                                        class="form-control"
                                        v-model="seatToEdit.seat_letter"
                                    />
                                    <label>Буква места</label>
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
                            @click="onUpdateSeat"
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