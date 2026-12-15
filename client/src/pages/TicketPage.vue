
<script setup>
import { ref, onBeforeMount } from 'vue';
import axios from 'axios';

const tickets = ref([]);
const clients = ref([]);
const flights = ref([]);
const seats = ref([]);

const ticketToAdd = ref({});
const ticketToEdit = ref({});

async function fetchTickets() {
    const r = await axios.get('/api/tickets/');
    tickets.value = r.data.results;
}

async function fetchClients() {
    const r = await axios.get('/api/clients/');
    clients.value = r.data.results;
}

async function fetchFlights() {
    const r = await axios.get('/api/flights/');
    flights.value = r.data.results;
}

async function fetchSeats() {
    const r = await axios.get('/api/seats/');
    seats.value = r.data.results;
}

async function onTicketAdd() {
    await axios.post('/api/tickets/', {
        ...ticketToAdd.value,
    });
    ticketToAdd.value = {};
    await fetchTickets();
}

async function onRemoveClick(ticket) {
    await axios.delete(`/api/tickets/${ticket.id}/`);
    await fetchTickets();
}

async function onTicketEditClick(ticket) {
    ticketToEdit.value = { ...ticket };
}

async function onUpdateTicket() {
    await axios.put(`/api/tickets/${ticketToEdit.value.id}/`, {
        ...ticketToEdit.value,
    });
    await fetchTickets();
}

onBeforeMount(() => {
    fetchTickets();
    fetchClients();
    fetchFlights();
    fetchSeats();
})
</script>

<template>
    <div class="container mt-4">
        <h2>Билеты</h2>

        <form @submit.prevent.stop="onTicketAdd">
            <div class="row g-2 mb-3">
                <div class="col">
                    <div class="form-floating">
                        <select
                            class="form-select"
                            v-model="ticketToAdd.client"
                            required
                        >
                            <option
                                :value="item.id"
                                v-for="item in clients"
                                :key="item.id"
                            >
                                {{ item.username || item.id }}
                            </option>
                        </select>
                        <label>Клиент</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <select
                            class="form-select"
                            v-model="ticketToAdd.flight"
                            required
                        >
                            <option
                                :value="item.id"
                                v-for="item in flights"
                                :key="item.id"
                            >
                                {{ item.number }}
                            </option>
                        </select>
                        <label>Рейс</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <select
                            class="form-select"
                            v-model="ticketToAdd.seat"
                            required
                        >
                            <option
                                :value="item.id"
                                v-for="item in seats"
                                :key="item.id"
                            >
                                {{ item.row_number }}{{ item.seat_letter }}
                            </option>
                        </select>
                        <label>Место</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="number"
                            step="0.01"
                            class="form-control"
                            v-model="ticketToAdd.price"
                            required
                        />
                        <label>Цена</label>
                    </div>
                </div>

                <div class="col">
                    <div class="form-floating">
                        <input
                            type="date"
                            class="form-control"
                            v-model="ticketToAdd.purchase_date"
                            required
                        />
                        <label>Дата покупки</label>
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
            v-for="item in tickets"
            :key="item.id"
            class="card mb-2"
        >
            <div class="card-body d-flex justify-content-between align-items-center">
                <div>
                    <h5 class="mb-1">Билет №{{ item.id }}</h5>
                    <div>Клиент: {{ item.client_instance.username  }}</div>
                    <div>
                        <div>
                            Рейс: {{ item.flight_instance.departure_airport.city }}
                            -> {{ item.flight_instance.arrival_airport.city }}
                        </div>
                    </div>
                    <div>Место: {{ item.seat_instance.row_number }}{{ item.seat_instance.seat_letter }}</div>
                    <div>Цена: {{ item.price }}</div>
                    <div>Дата покупки: {{ item.purchase_date }}</div>
                </div>

                <div class="d-flex gap-2">
                    <button
                        class="btn btn-success"
                        @click="onTicketEditClick(item)"
                        data-bs-toggle="modal"
                        data-bs-target="#editTicketModal"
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

        <div class="modal fade" id="editTicketModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Редактировать билет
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
                                        v-model="ticketToEdit.client"
                                    >
                                        <option
                                            :value="item.id"
                                            v-for="item in clients"
                                            :key="item.id"
                                        >
                                            {{ item.username || item.id }}
                                        </option>
                                    </select>
                                    <label>Клиент</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <select
                                        class="form-select"
                                        v-model="ticketToEdit.flight"
                                    >
                                        <option
                                            :value="item.id"
                                            v-for="item in flights"
                                            :key="item.id"
                                        >
                                            {{ item.number }}
                                        </option>
                                    </select>
                                    <label>Рейс</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <select
                                        class="form-select"
                                        v-model="ticketToEdit.seat"
                                    >
                                        <option
                                            :value="item.id"
                                            v-for="item in seats"
                                            :key="item.id"
                                        >
                                            {{ item.row_number }}{{ item.seat_letter }}
                                        </option>
                                    </select>
                                    <label>Место</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="number"
                                        step="0.01"
                                        class="form-control"
                                        v-model="ticketToEdit.price"
                                    />
                                    <label>Цена</label>
                                </div>
                            </div>

                            <div class="col-12">
                                <div class="form-floating">
                                    <input
                                        type="date"
                                        class="form-control"
                                        v-model="ticketToEdit.purchase_date"
                                    />
                                    <label>Дата покупки</label>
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
                            @click="onUpdateTicket"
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
