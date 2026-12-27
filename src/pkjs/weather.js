// Weather from Open-Meteo for the weather complication.
// Adapted from Your Style Light by Axel Kark.
//
// Nothing here runs unless the user has switched the weather on: neither the
// phone's location nor the network is touched before that.

var WEATHER_URL = 'https://api.open-meteo.com/v1/forecast';
var REQUEST_TIMEOUT_MS = 15000;

// Condition codes = position in the icon strip; must match COND_* in
// src/c/main.c and GLYPHS in tools/make_icons.py
var COND_CLEAR = 0, COND_CLEAR_NIGHT = 1, COND_PARTLY = 2, COND_PARTLY_NIGHT = 3,
    COND_CLOUDY = 4, COND_FOG = 5, COND_DRIZZLE = 6, COND_RAIN = 7,
    COND_SHOWERS = 8, COND_SNOW = 9, COND_SLEET = 10, COND_STORM = 11;

// Settings only the phone needs. They are not declared in package.json, so
// they must be removed before a message goes to the watch.
var PHONE_ONLY_KEYS = ['weathersymbol', 'weatherunit'];

// WMO weather codes to the twelve symbols
function conditionFor(code, isDay) {
  if (code === 0) { return isDay ? COND_CLEAR : COND_CLEAR_NIGHT; }
  if (code === 1 || code === 2) { return isDay ? COND_PARTLY : COND_PARTLY_NIGHT; }
  if (code === 45 || code === 48) { return COND_FOG; }
  if (code >= 51 && code <= 55) { return COND_DRIZZLE; }
  if (code === 56 || code === 57) { return COND_SLEET; }
  if (code >= 61 && code <= 65) { return COND_RAIN; }
  if (code === 66 || code === 67) { return COND_SLEET; }
  if (code >= 71 && code <= 77) { return COND_SNOW; }
  if (code >= 80 && code <= 82) { return COND_SHOWERS; }
  if (code === 85 || code === 86) { return COND_SNOW; }
  if (code >= 95) { return COND_STORM; }
  return COND_CLOUDY;
}

function storedSettings() {
  try {
    return JSON.parse(localStorage.getItem('clay-settings') || '{}') || {};
  } catch (e) {
    return {};
  }
}

// The Pebble app does not tell us its unit setting, so "automatic" goes by the
// phone's region. Anyone it gets wrong can pick the unit on the settings page.
var FAHRENHEIT_REGIONS = /-(US|BS|BZ|KY|FM|MH|PW|LR)\b/i;

function useFahrenheit(settings) {
  if (settings.weatherunit === '1') { return false; }
  if (settings.weatherunit === '2') { return true; }
  var locale = (typeof navigator !== 'undefined' && navigator.language) || '';
  return FAHRENHEIT_REGIONS.test(locale);
}

function fetchWeather(lat, lon) {
  var settings = storedSettings();
  // two decimals are about 1 km: plenty for a forecast, and no more of the
  // user's position than the service needs
  var url = WEATHER_URL +
    '?latitude=' + lat.toFixed(2) +
    '&longitude=' + lon.toFixed(2) +
    '&current=weather_code,is_day' +
    '&daily=weather_code,temperature_2m_max,temperature_2m_min' +
    '&timezone=auto&forecast_days=1' +
    '&temperature_unit=' + (useFahrenheit(settings) ? 'fahrenheit' : 'celsius');

  var request = new XMLHttpRequest();
  request.open('GET', url, true);
  request.timeout = REQUEST_TIMEOUT_MS;
  request.onload = function () {
    if (request.status !== 200) {
      console.log('weather: HTTP ' + request.status);
      return;
    }
    var message;
    try {
      var data = JSON.parse(request.responseText);
      message = {
        weathercond: settings.weathersymbol === '1' ?
          conditionFor(data.daily.weather_code[0], true) :
          conditionFor(data.current.weather_code, data.current.is_day),
        weatherlo: Math.round(data.daily.temperature_2m_min[0]),
        weatherhi: Math.round(data.daily.temperature_2m_max[0])
      };
    } catch (e) {
      console.log('weather: unreadable answer: ' + e.message);
      return;
    }
    Pebble.sendAppMessage(message, null, function () {
      console.log('weather: could not send to the watch');
    });
  };
  request.onerror = function () { console.log('weather: network error'); };
  request.ontimeout = function () { console.log('weather: timeout'); };
  request.send();
}

function refresh() {
  if (!storedSettings().showweather) { return; }
  navigator.geolocation.getCurrentPosition(
    function (pos) { fetchWeather(pos.coords.latitude, pos.coords.longitude); },
    function (err) { console.log('weather: no location: ' + err.message); },
    { enableHighAccuracy: false, maximumAge: 1800000, timeout: 15000 }
  );
}

module.exports = { refresh: refresh, PHONE_ONLY_KEYS: PHONE_ONLY_KEYS };
