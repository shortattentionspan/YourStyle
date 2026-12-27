// Number of notifications for the notification complication.
//
// Watchfaces cannot read the notifications on the watch, but recent Pebble
// phone apps offer the ones in the phone's notification shade as a "source".
// Only their number is used and sent to the watch, never what is in them.
//
// Nothing here runs unless the user has switched the display on, so the phone
// does not ask for the Notifications permission before that.

var RETRY_MS = 5000;

var subscription = null;
var wanted = null;     // the count the watch should show
var sending = false;
var retryTimer = null;

function enabled() {
  try {
    return !!(JSON.parse(localStorage.getItem('clay-settings') || '{}') || {}).shownotif;
  } catch (e) {
    return false;
  }
}

// Sends the latest count, one message at a time
function send() {
  if (sending || wanted === null) { return; }
  var count = wanted;
  sending = true;
  clearTimeout(retryTimer);
  Pebble.sendAppMessage({ notifcount: count }, function () {
    sending = false;
    if (wanted !== count) { send(); }
  }, function () {
    sending = false;
    retryTimer = setTimeout(send, RETRY_MS);
  });
}

function setCount(count) {
  if (count === wanted) { return; }
  wanted = count;
  send();
}

// Starts or stops following the notifications, according to the settings
function update() {
  if (!enabled()) {
    if (subscription) { subscription.unsubscribe(); }
    subscription = null;
    clearTimeout(retryTimer);
    wanted = null;
    return;
  }
  if (subscription) { return; }
  if (typeof Pebble.subscribeToSource !== 'function') {
    console.log('notifications: this version of the Pebble app does not offer them');
    return;
  }
  subscription = Pebble.subscribeToSource({
    category: 'notifications',
    item: 'notification',
    properties: ['app'],   // the least that can be asked for; not used
    onData: function (data) {
      setCount(Math.min(((data && data.instances) || []).length, 255));
    },
    onError: function (error) {
      console.log('notifications: ' + JSON.stringify(error));
      subscription = null;   // so that saving the settings tries again
      setCount(0);
    }
  });
}

module.exports = { update: update };
