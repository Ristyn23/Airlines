
<script setup>
import { onBeforeMount, ref, computed, watch } from 'vue';
import axios from 'axios';

const clients = ref([]);

const page = ref(1);
const pageItemsCount = ref(10);
const totalCount = ref(0);
const loading = ref(false);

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
    } finally {
        loading.value = false;
    }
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
    <div v-if="loading">Гружу данные</div>

    <table class="table">
        <thead>
            <tr>
                <th scope="col">#</th>
                <th scope="col">ФИО</th>
                <th scope="col">username</th>
            </tr>
        </thead>

        <tbody>
            <tr v-for="client in clientsFiltered" :key="client.id">
                <th scope="row">{{ client.id }}</th>
                <td>{{ client.last_name }} {{ client.first_name }}</td>
                <td>{{ client.username }}</td>
            </tr>
        </tbody>
    </table>

    <nav aria-label="Page navigation example">
        <ul class="pagination justify-content-center">
            <li
                class="page-item"
                :class="{ disabled: page <= 1 }"
                @click="page > 1 && (page -= 1)"
            >
                <a class="page-link" href="#" @click.prevent>Previous</a>
            </li>

            <li
                v-for="pageNumber in pagesCount"
                :key="pageNumber"
                class="page-item"
                :class="{ active: page === pageNumber }"
                @click="page = pageNumber"
            >
                <a class="page-link" href="#" @click.prevent>
                    {{ pageNumber }}
                </a>
            </li>

            <li
                class="page-item"
                :class="{ disabled: page >= pagesCount }"
                @click="page < pagesCount && (page += 1)"
            >
                <a class="page-link" href="#" @click.prevent>Next</a>
            </li>
        </ul>
    </nav>
</template>

<style></style>
