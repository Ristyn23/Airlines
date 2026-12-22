<script setup>
import { ref, onBeforeMount, computed, watch } from 'vue';
import axios from 'axios';
import useProfileStore from '@/stores/profileStore';

const profileStore = useProfileStore();

const selectedClientId = ref('');

const filters = ref({
    ticket_id: '',
    flight: '',
    seat: '',
    flight_price: '',
    purchase_date: ''
});

const tickets = ref([]);
const statistics = ref({});
const clients = ref([]);
const flights = ref([]);
const seats = ref([]);

const ticketToAdd = ref({});
const ticketToEdit = ref({});

const page = ref(1);
const pageItemsCount = ref(10);
const totalCount = ref(0);
const loading = ref(false);
const actionError = ref('');


async function fetchTickets() {
    loading.value = true;

    const params = {
        ...filters.value,
        page: page.value,
    };

    if (profileStore.isSuperuser && selectedClientId.value) {
        params.client = selectedClientId.value;
    }

    const r = await axios.get('/api/tickets/', { params });

    tickets.value = r.data.results;
    totalCount.value = r.data.count;

    const stats = await axios.get('/api/tickets/stats/', { params });

    statistics.value = stats.data;
    loading.value = false;
}


const pagesCount = computed(() => {
    return Math.ceil(
        totalCount.value / pageItemsCount.value
    );
});


const ticketsFiltered = computed(() => {
    return tickets.value;
});


watch(page, () => {
    fetchTickets();
});


function dropFilters() {
    filters.value = {
        ticket_id: '',
        flight: '',
        seat: '',
        flight_price: '',
        purchase_date: ''
    };

    selectedClientId.value = '';
    page.value = 1;

    fetchTickets();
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


// Покупка билета
async function onTicketAdd() {
    actionError.value = '';

    try {
        await axios.post('/api/tickets/', {
            ...ticketToAdd.value,
        });

        ticketToAdd.value = {};

        await fetchTickets();

    } catch (error) {
        if (error.response?.status === 403) {
            actionError.value =
                'Для покупки билета необходимо подтвердить TOTP.';
        } else {
            actionError.value =
                'Не удалось добавить билет. Проверьте введённые данные.';
        }
    }
}


// Отмена билета
async function onRemoveClick(ticket) {
    actionError.value = '';

    try {
        await axios.delete(`/api/tickets/${ticket.id}/`);

        await fetchTickets();

    } catch (error) {
        if (error.response?.status === 403) {
            actionError.value =
                'Для отмены билета необходимо подтвердить TOTP.';
        } else {
            actionError.value =
                'Не удалось отменить билет.';
        }
    }
}


async function onTicketEditClick(ticket) {
    ticketToEdit.value = { ...ticket };
}


async function onUpdateTicket() {
    await axios.put(
        `/api/tickets/${ticketToEdit.value.id}/`,
        {
            ...ticketToEdit.value,
        }
    );

    await fetchTickets();
}


onBeforeMount(() => {
    fetchTickets();
    fetchClients();
    fetchFlights();
    fetchSeats();
});
</script>


<template>
    <div class="container mt-4">

        <h2>Билеты</h2>

        <div
            v-if="actionError"
            class="alert alert-warning"
            role="alert"
        >
            {{ actionError }}

            <router-link
                to="/totp"
                class="alert-link"
            >
                Открыть проверку TOTP
            </router-link>
        </div>


        <div class="alert alert-light border mb-3">
            Количество билетов: {{ statistics.count }}
        </div>


        <div
            v-if="profileStore.isSuperuser"
            class="mb-3"
        >
            <select
                class="form-select"
                v-model="selectedClientId"
                @change="fetchTickets"
            >
                <option value="">
                    Все клиенты
                </option>

                <option
                    v-for="client in clients"
                    :key="client.id"
                    :value="client.id"
                >
                    {{ client.username }}
                </option>
            </select>
        </div>


        <div class="row g-2 mb-3">

            <div class="col">
                <input
                    type="number"
                    class="form-control"
                    placeholder="Номер билета"
                    v-model="filters.ticket_id"
                    @input="fetchTickets"
                />
            </div>

            <div class="col">
                <select
                    class="form-select"
                    v-model="filters.flight"
                    @change="fetchTickets"
                >
                    <option value="">
                        Рейс
                    </option>

                    <option
                        v-for="item in flights"
                        :key="item.id"
                        :value="item.id"
                    >
                        {{ item.number }}
                    </option>
                </select>
            </div>

            <div class="col">
                <select
                    class="form-select"
                    v-model="filters.seat"
                    @change="fetchTickets"
                >
                    <option value="">
                        Место
                    </option>

                    <option
                        v-for="item in seats"
                        :key="item.id"
                        :value="item.id"
                    >
                        {{ item.row_number }}{{ item.seat_letter }}
                    </option>
                </select>
            </div>

            <div class="col">
                <input
                    type="number"
                    step="0.01"
                    class="form-control"
                    placeholder="Цена"
                    v-model="filters.flight_price"
                    @input="fetchTickets"
                />
            </div>

            <div class="col">
                <input
                    type="date"
                    class="form-control"
                    title="Дата покупки"
                    v-model="filters.purchase_date"
                    @change="fetchTickets"
                />
            </div>

            <div class="col-auto">
                <button
                    type="button"
                    class="btn btn-secondary h-100"
                    @click="dropFilters"
                >
                    Сбросить фильтры
                </button>
            </div>

        </div>


        <form @submit.prevent.stop="onTicketAdd">

            <div class="row g-2 mb-3">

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


                <div class="col-auto">
                    <button class="btn btn-primary h-100">
                        Добавить
                    </button>
                </div>

            </div>

        </form>


        <div
            v-for="item in ticketsFiltered"
            :key="item.id"
            class="card mb-2"
        >

            <div class="card-body d-flex justify-content-between align-items-center">

                <div>

                    <h5 class="mb-1">
                        Билет №{{ item.id }}
                    </h5>

                    <div>
                        Номер рейса:
                        <strong>{{ item.flight_instance.number }}</strong>
                    </div>

                    <div>
                        <h6>
                            Рейс:
                            {{ item.flight_instance.departure_airport.city }}->
                            {{ item.flight_instance.arrival_airport.city }}
                        </h6>
                    </div>

                    <div>
                        Клиент:
                        {{ item.client_instance.username }}
                    </div>

                    <div>
                        <h5>
                            Имя:
                            {{ item.client_instance.first_name }}
                            {{ item.client_instance.last_name }}
                        </h5>
                    </div>

                    <div>
                        Место:
                        <strong>
                            {{ item.seat_instance.row_number }}{{ item.seat_instance.seat_letter }}
                        </strong>
                    </div>

                    <div>
                        Дата рейса:
                        {{ item.flight_instance.depature_date }}
                    </div>

                    <div>
                        Время вылета UTC+8:
                        {{ item.flight_instance.depature_time }}
                    </div>

                    <div>
                        Дата прилёта:
                        {{ item.flight_instance.arrival_date }}
                    </div>

                    <div>
                        Время прилёта UTC+8:
                        {{ item.flight_instance.arrival_time }}
                    </div>

                    <div>
                        Цена:
                        {{ item.flight_instance.price }}
                    </div>

                </div>

            </div>

        </div>


        <nav aria-label="Page navigation example">

            <ul class="pagination justify-content-center">

                <li
                    class="page-item disabled"
                    v-if="page <= 1"
                >
                    <a class="page-link" href="#">
                        <<
                    </a>
                </li>

                <li
                    class="page-item"
                    @click="page = 1"
                    v-if="page !== 1"
                >
                    <a class="page-link" href="#">
                        <<
                    </a>
                </li>


                <li
                    class="page-item disabled"
                    v-if="page <= 1"
                >
                    <a class="page-link" href="#">
                        <
                    </a>
                </li>

                <li
                    class="page-item"
                    @click="page -= 1"
                    v-if="page !== 1"
                >
                    <a class="page-link" href="#">
                        <
                    </a>
                </li>


                <li
                    @click="page = page - 1"
                    class="page-item"
                    v-if="page - 1 > 0"
                >
                    <a class="page-link">
                        {{ page - 1 }}
                    </a>
                </li>


                <li
                    class="page-item active"
                    v-if="page > 0"
                >
                    <span class="page-link">
                        {{ page }}
                    </span>
                </li>


                <li
                    @click="page = page + 1"
                    class="page-item"
                    v-if="page + 1 < pagesCount"
                >
                    <a class="page-link">
                        {{ page + 1 }}
                    </a>
                </li>


                <li
                    @click="page = page + 2"
                    class="page-item"
                    v-if="page + 2 < pagesCount"
                >
                    <a class="page-link">
                        {{ page + 2 }}
                    </a>
                </li>


                <li class="page-item">
                    <a
                        class="page-link"
                        href="#"
                        @click="page += 1"
                        v-if="page !== pagesCount-1"
                    >
                        >
                    </a>
                </li>

                <li
                    class="page-item disabled"
                    v-if="page === pagesCount-1"
                >
                    <a class="page-link" href="#">
                        >
                    </a>
                </li>


                <li class="page-item">
                    <a
                        class="page-link"
                        href="#"
                        @click="page = pagesCount-1"
                        v-if="page !== pagesCount-1"
                    >
                        >>
                    </a>
                </li>

                <li
                    class="page-item disabled"
                    v-if="page === pagesCount-1"
                >
                    <a class="page-link" href="#">
                        >>
                    </a>
                </li>

            </ul>

        </nav>

    </div>
</template>


<style>
</style>