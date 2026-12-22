<script setup>
import { onBeforeMount, ref, computed, watch } from 'vue';
import axios from 'axios';

const clients = ref([]);
const statistics = ref({});

const page = ref(1);
const pageItemsCount = ref(10);
const totalCount = ref(0);
const loading = ref(false);

const clientToEdit = ref({});

async function fetchClients() {
    loading.value = true;

    try {
        const r = await axios.get('/api/clients/', {
            params: {
                page: page.value,
            }
        });

        clients.value = r.data.results;
        totalCount.value = r.data.count;
        const stats = await axios.get('/api/clients/stats/');
        statistics.value = stats.data;
    } finally {
        loading.value = false;
    }
}

async function onClientEditClick(client) {
    clientToEdit.value = { ...client };
}

async function onClientUpdate() {
    await axios.put(`/api/clients/${clientToEdit.value.id}/`, {
        first_name: clientToEdit.value.first_name,
        last_name: clientToEdit.value.last_name,
        username: clientToEdit.value.username,
        email: clientToEdit.value.email,
    });

    await fetchClients();
}

const pagesCount = computed(() => {
    return Math.ceil(totalCount.value / pageItemsCount.value);
});

const clientsFiltered = computed(() => {
    return clients.value;
});

watch(page, () => {
    fetchClients();
});

onBeforeMount(() => {
    fetchClients();
});
</script>

<template>
    <div class="container mt-4">

        <div class="alert alert-light border mb-3">
            Количество клиентов: {{ statistics.count }}
        </div>

        <table class="table">
            <thead>
                <tr>
                    <th scope="col">#</th>
                    <th scope="col">ФИО</th>
                    <th scope="col">username</th>
                    <th scope="col">Действия</th>
                </tr>
            </thead>

            <tbody>
                <tr v-for="client in clientsFiltered" :key="client.id">
                    <th scope="row">{{ client.id }}</th>
                    <td>{{ client.last_name }} {{ client.first_name }}</td>
                    <td>{{ client.username }}</td>
                    <td>
                        <button
                            class="btn btn-success"
                            @click="onClientEditClick(client)"
                            data-bs-toggle="modal"
                            data-bs-target="#editClientModal"
                        >
                            Редактировать
                        </button>
                    </td>
                </tr>
            </tbody>
        </table>

        <nav aria-label="Page navigation example">
        <ul class="pagination justify-content-center">

            <li class="page-item disabled" v-if="page <= 1">
            <a class="page-link" href="#"><<</a>
            </li>
            <li class="page-item " @click="page = 1" v-if="page !== 1">
            <a class="page-link" href="#"><<</a>
            </li>
            
            <li class="page-item disabled" v-if="page <= 1">
            <a class="page-link" href="#"><</a>
            </li>
            <li class="page-item " @click="page -= 1" v-if="page !== 1">
            <a class="page-link" href="#"><</a>
            </li>

            <li @click="page = page - 1" class="page-item" v-if="page - 1 > 0"><a class="page-link" >{{ page - 1 }}</a></li>
            <li  class="page-item active" v-if="page > 0"><span href="" class="page-link">{{ page }}</span></li>
            <li @click="page = page + 1" class="page-item" v-if="page + 1 < pagesCount"><a class="page-link" >{{ page + 1 }}</a></li>
            <li @click="page = page + 2" class="page-item" v-if="page + 2 < pagesCount"><a class="page-link" >{{ page + 2 }}</a></li>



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

        <div class="modal fade" id="editClientModal" tabindex="-1">
            <div class="modal-dialog">
                <div class="modal-content">
                    <div class="modal-header">
                        <h1 class="modal-title fs-5">
                            Редактировать клиента
                        </h1>

                        <button
                            type="button"
                            class="btn-close"
                            data-bs-dismiss="modal"
                            aria-label="Close"
                        ></button>
                    </div>

                    <div class="modal-body">
                        <div class="mb-3">
                            <label class="form-label">Фамилия</label>
                            <input
                                type="text"
                                class="form-control"
                                v-model="clientToEdit.last_name"
                            >
                        </div>

                        <div class="mb-3">
                            <label class="form-label">Имя</label>
                            <input
                                type="text"
                                class="form-control"
                                v-model="clientToEdit.first_name"
                            >
                        </div>

                        <div class="mb-3">
                            <label class="form-label">Username</label>
                            <input
                                type="text"
                                class="form-control"
                                v-model="clientToEdit.username"
                            >
                        </div>

                        <div class="mb-3">
                            <label class="form-label">Email</label>
                            <input
                                type="email"
                                class="form-control"
                                v-model="clientToEdit.email"
                            >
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
                            @click="onClientUpdate"
                        >
                            Сохранить
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<style></style>