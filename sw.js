// Service Worker - 燃动训练 PWA
// 策略：应用壳缓存优先，确保离线可用

const CACHE_NAME = 'fitness-app-v1';
const APP_SHELL = [
  '.',
  'index.html',
  'manifest.json',
  'icons/icon-192.png',
  'icons/icon-512.png'
];

// ---- 安装：预缓存应用壳 ----
self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => {
      console.log('[SW] 预缓存应用壳...');
      return cache.addAll(APP_SHELL);
    }).then(() => {
      console.log('[SW] 安装完成，跳过等待');
      return self.skipWaiting();
    })
  );
});

// ---- 激活：清理旧缓存 ----
self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => {
      return Promise.all(
        keys.filter(key => key !== CACHE_NAME).map(key => {
          console.log('[SW] 清理旧缓存:', key);
          return caches.delete(key);
        })
      );
    }).then(() => {
      console.log('[SW] 激活完成，接管页面');
      return self.clients.claim();
    })
  );
});

// ---- 请求拦截：缓存优先，网络更新 ----
self.addEventListener('fetch', event => {
  // 只处理 GET 请求
  if (event.request.method !== 'GET') return;

  event.respondWith(
    caches.match(event.request).then(cached => {
      // 发起网络请求更新缓存（后台）
      const fetchPromise = fetch(event.request).then(response => {
        if (response && response.status === 200) {
          const cloned = response.clone();
          caches.open(CACHE_NAME).then(cache => {
            cache.put(event.request, cloned);
          });
        }
        return response;
      }).catch(() => {
        // 网络失败，如果已缓存则无影响
        console.log('[SW] 离线模式，使用缓存:', event.request.url);
      });

      // 返回缓存（立即），同时后台更新
      return cached || fetchPromise;
    })
  );
});
