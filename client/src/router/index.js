import LoginPage from '@/pages/LoginPage.vue';
import MainPage from '@/pages/MainPage.vue';
import ClientsPage from '@/pages/ClientsPage.vue';
import PlanesPage from '@/pages/PlanesPage.vue';
import FlightsPage from '@/pages/FlightsPage.vue';
import SeatsPage from '@/pages/SeatsPage.vue';
import TicketPage from '@/pages/TicketPage.vue';
import AeroportPage from '@/pages/AeroportsPage.vue';
import TOTPPage from '@/pages/TOTPPage.vue';

import {
    createRouter,
    createWebHistory
} from 'vue-router';

const router = createRouter({
    history: createWebHistory(import.meta.env.BASE_URL),
    linkActiveClass: 'active',
    linkExactActiveClass: 'active-exact',

    routes: [
        {
            path: "/",
            component: MainPage
        },
        {
            path: "/login",
            component: LoginPage
        },
        {
            path: "/clients",
            component: ClientsPage
        },
        {
            path: "/planes",
            component: PlanesPage
        },
        {
            path: "/seats",
            component: SeatsPage
        },
        {
            path: "/flights",
            component: FlightsPage
        },
        {
            path: "/tickets",
            component: TicketPage
        },
        {
            path: "/aeroports",
            component: AeroportPage
        },
        {
            path: "/totp",
            component: TOTPPage
        }
    ],
});

export default router;