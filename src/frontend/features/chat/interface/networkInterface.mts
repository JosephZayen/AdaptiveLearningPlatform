export interface NetworkInterface {
    /*
    NEW_CHAT_PATH;
    ASK_AI_PATH;
    SUCCESS;
    */

    // methods
    init;
    fetchNewChatId;
    askai
    requestChats
    /** 
     * 发送chat_id，以及messages，进行全量更新（聊天栏目粒度）
     * @param chatId
     * @returns promise object
     */
    updateChat
}