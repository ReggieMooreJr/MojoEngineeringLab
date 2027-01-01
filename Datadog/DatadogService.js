/* Shared browser RUM service. Disabled unless explicitly configured and consented. */
class DatadogService {
  static start(config) {
    if (!config?.enabled || !config.applicationId || !config.clientToken ||
        window.localStorage.getItem('mojo-observability-consent') !== 'granted' ||
        window.DD_RUM || document.getElementById('mojo-dd-sdk')) return;
    const script = document.createElement('script');
    script.id = 'mojo-dd-sdk';
    script.src = 'https://www.datadoghq-browser-agent.com/us1/v6/datadog-rum.js';
    script.async = true;
    script.onload = () => window.DD_RUM?.init({
      applicationId: config.applicationId, clientToken: config.clientToken,
      site: config.site || 'datadoghq.com', service: 'mojo-engineering-lab',
      env: 'production', sessionSampleRate: 10, sessionReplaySampleRate: 0,
      trackUserInteractions: false, trackResources: true, trackLongTasks: true,
      defaultPrivacyLevel: 'mask',
      beforeSend(event) {
        // Strip query strings and fragments from URL fields; discard custom context.
        for (const obj of [event.view, event.resource, event.error, event.view?.referrer && event.view]) {
          if (!obj) continue;
          for (const key of ['url','referrer']) if (typeof obj[key] === 'string') obj[key] = obj[key].split(/[?#]/)[0];
        }
        if (event.type === 'error') return false; // Error messages can contain sensitive data.
        delete event.context; delete event.usr;
        return true;
      }
    });
    document.head.appendChild(script);
  }
}
try { DatadogService.start(window.MOJO_DATADOG_CONFIG); } catch (_) { /* Monitoring must not break the site. */ }
