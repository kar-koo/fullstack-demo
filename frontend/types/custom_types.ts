export type Video = {
    id: string;
    title: string;
    description: string;
    thumbnailUrl: string;
    viewCount: string;
    channel:{
        channelId: string;
        channelTitle: string;
        channelImage: string;
    };
    publishedDate: string;

};