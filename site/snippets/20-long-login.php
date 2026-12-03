<?php
// Code Snippet 20 "MoneyViel: long-lived Remember Me login (autopilot)" — scope global, active since 2026-12-03.
// 1) A login with "Remember Me" ticked lasts 1 year instead of 14 days.
// 2) While a remembered admin session is used (e.g. by the autopilot opening wp-admin),
//    it is quietly renewed for another year about once a week, so no new login is needed.
// Logins without "Remember Me" are unchanged.
add_filter('auth_cookie_expiration', function ($length, $user_id, $remember) {
    return $remember ? YEAR_IN_SECONDS : $length;
}, 10, 3);

add_action('admin_init', function () {
    if (wp_doing_ajax() || (defined('REST_REQUEST') && REST_REQUEST) || !is_user_logged_in()) return;
    $c = wp_parse_auth_cookie('', 'logged_in');
    if (!$c || empty($c['expiration'])) return;
    $left = (int) $c['expiration'] - time();
    // only remembered sessions (more than 3 days left), renewed at most weekly
    if ($left > 3 * DAY_IN_SECONDS && $left < YEAR_IN_SECONDS - 7 * DAY_IN_SECONDS) {
        $uid = get_current_user_id();
        $old = isset($c['token']) ? $c['token'] : '';
        wp_set_auth_cookie($uid, true, is_ssl());
        if ($old) { WP_Session_Tokens::get_instance($uid)->destroy($old); }
    }
});
