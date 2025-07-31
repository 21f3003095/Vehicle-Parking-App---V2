import { createRouter, createWebHistory } from 'vue-router'
import LogIn from '@/views/LogIn.vue'
import RegisTer from '@/views/RegisTer.vue'
import DashBoard from '@/views/DashBoard.vue'
import ParkingLots from '@/views/ParkingLots.vue'
import BookNow from '../views/BookNow.vue'
import SummAry from '@/views/SummAry.vue'
import AdminDashboard from '../views/AdminDashboard.vue' 
import UserTable from '../components/UserTable.vue'


const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', name: 'Login', component: LogIn },
  { path: '/register', name: 'Register', component: RegisTer },
  { path: '/dashboard', name: 'Dashboard', component: DashBoard },
  { path: '/parking-lots', name: 'ParkingLots', component: ParkingLots },
  { path: '/Users', name: 'UserTable', component: UserTable},
  // { path: '/book/:id', name: 'BookNow', component: BookNow, props: true },
  {
  path: '/book/:id',
  name: 'BookNow',
  component: () => import('@/views/BookNow.vue')  // or the actual file name
  },
  { path: '/summary', name: 'Summary', component: SummAry },
  { path: '/:pathMatch(.*)*', redirect: '/login' },
  { path: '/admin/dashboard', name: 'AdminDashboard', component: AdminDashboard,},// Admin Dashboard route
]

const router = createRouter({
  history: createWebHistory(),
  routes
})





export default router
